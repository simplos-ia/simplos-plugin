#!/usr/bin/env python3
"""Ativador do Plugin Simplös (cliente). Instala o pacote completo de skills.

Uso:
  python3 ativar.py --chave SIMP-XXXX-XXXX-XXXX --destino ~/.claude/skills
  python3 ativar.py --zip plugin-simplos-v2.zip --destino ~/.claude/skills

Contrato com o servidor de licenças (a implementar):
  POST {endpoint}  JSON {"chave": "...", "dispositivo": "<hash>", "versao_plugin": "2.0.0"}
  200 -> {"url": "<link temporário do zip>", "sha256": "<hash>", "versao": "2.x", "skills": 138}
  4xx -> {"erro": "chave_invalida" | "limite_ativacoes" | "licenca_revogada"}
Somente biblioteca padrão do Python.
"""
import argparse, hashlib, io, json, os, platform, sys, urllib.request, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(os.path.dirname(AQUI), "licenca.json")


def carregar_config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


def dispositivo():
    base = f"{platform.node()}|{platform.system()}|{os.path.expanduser('~')}"
    return hashlib.sha256(base.encode()).hexdigest()[:32]


def pedir_pacote(endpoint, chave):
    corpo = json.dumps({"chave": chave.strip().upper(), "dispositivo": dispositivo(), "versao_plugin": "2.0.0"}).encode()
    req = urllib.request.Request(endpoint, data=corpo, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            erro = json.load(e).get("erro", str(e))
        except Exception:
            erro = str(e)
        sys.exit(f"Ativação recusada: {erro}")


def baixar(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def instalar(dados_zip, destino, sha256=None):
    if sha256:
        calc = hashlib.sha256(dados_zip).hexdigest()
        if calc.lower() != sha256.lower():
            sys.exit("Arquivo corrompido ou alterado (SHA-256 não confere). Nada foi instalado.")
    destino = os.path.abspath(os.path.expanduser(destino))
    os.makedirs(destino, exist_ok=True)
    instaladas = set()
    with zipfile.ZipFile(io.BytesIO(dados_zip)) as z:
        for info in z.infolist():
            partes = info.filename.replace("\\", "/").split("/")
            if "skills" not in partes or info.is_dir():
                continue
            rel = partes[partes.index("skills") + 1:]
            if len(rel) < 2 or any(p in ("", ".", "..") for p in rel):
                continue
            alvo = os.path.abspath(os.path.join(destino, *rel))
            if not alvo.startswith(destino + os.sep):
                continue
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with z.open(info) as src, open(alvo, "wb") as dst:
                dst.write(src.read())
            instaladas.add(rel[0])
    with open(os.path.join(destino, ".simplos-instalacao.json"), "w", encoding="utf-8") as f:
        json.dump({"skills": sorted(instaladas)}, f, ensure_ascii=False, indent=1)
    return instaladas


def main():
    ap = argparse.ArgumentParser(description="Ativa o Plugin Simplös completo")
    ap.add_argument("--chave")
    ap.add_argument("--zip")
    ap.add_argument("--destino", required=True)
    a = ap.parse_args()
    if a.zip:
        with open(a.zip, "rb") as f:
            dados, sha = f.read(), None
    elif a.chave:
        cfg = carregar_config()
        if cfg.get("endpoint", "A_DEFINIR") == "A_DEFINIR":
            sys.exit("Servidor de licenças ainda não configurado. Baixe o zip na área de membros e use --zip.")
        resp = pedir_pacote(cfg["endpoint"], a.chave)
        dados, sha = baixar(resp["url"]), resp.get("sha256")
    else:
        sys.exit("Informe --chave ou --zip.")
    inst = instalar(dados, a.destino, sha)
    print(f"Plugin Simplös: {len(inst)} skills instaladas em {os.path.abspath(os.path.expanduser(a.destino))}. Reinicie o agente.")


if __name__ == "__main__":
    main()
