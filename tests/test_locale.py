"""Verifica as duas variantes locais contra uma ISO fornecida pelo usuário."""
from collections import Counter
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import idiomas as loc


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("A validação aceitou uma entrada inválida")


def verify(arc, code, rules):
    packed, report = loc.localize(arc, code, rules)
    assert packed[:8] == loc.HEADER
    cursor = len(loc.HEADER)
    counts = Counter()
    for group, (_, _, size, count) in enumerate(loc.GROUPS):
        base, english = loc.read_column(arc, group, 1)
        _, portuguese = loc.read_column(arc, group, 14)
        chunk = packed[cursor:cursor+size]
        cursor += size
        assert len(chunk) == size
        offsets = struct.unpack_from(f"<{count}I", chunk)
        pending = set(report["grupos"][group]["revisar"])
        for i, (pointer, en, pt) in enumerate(zip(offsets, english, portuguese)):
            pos = pointer - base
            assert count * 4 <= pos <= size - 2 and pos % 2 == 0
            end = pos
            while end < size and chunk[end:end+2] != b"\x00\x00":
                end += 2
            assert end < size
            result = chunk[pos:end].decode("utf-16le")
            assert bool(result.strip()) == bool(en.strip()), (group, i)
            assert loc.controls(result) == loc.controls(en), (group, i)
            status = loc.status(en, pt)
            valid = status in ("identico", "portugues")
            original = pt if valid else en
            counts[status] += 1
            counts["adaptados"] += int(result != original)
            assert (i in pending) == (bool(en.strip()) and not valid and result == en)
            key = f"{group}:{i}"
            if code == "pt-PT":
                assert result == original
            elif key in rules["entradas"]:
                assert result == rules["entradas"][key].replace("\n", "\r\n")
            elif not valid:
                assert result == en
            if key == "3:1617":
                assert result == ("Pressione START" if code == "pt-BR" else "Prima o botão START")
            if key == "0:10365" and code == "pt-BR":
                assert "câmera" in result and "<BUTTON_04>" in result
            if code == "pt-BR" and key in {"3:595", "3:621", "3:622"}:
                assert "salvar" in result.lower()
                if key != "3:595":
                    assert "<#>" in result
            if code == "pt-BR" and key in {"0:2786", "0:3978", "0:3980", "0:3983"}:
                assert result == "Tangerina"
            if code == "pt-BR" and key in {"0:4988", "0:4991"}:
                assert result == "Tangerineira"
            if code == "pt-BR" and key in {"0:1906", "0:3846", "0:3848", "0:3851"}:
                assert result == "Laranja sanguínea"
            if code == "pt-BR" and key in {"0:4814", "0:4817"}:
                assert result == "Laranjeira sanguínea"
            if code == "pt-BR" and key == "0:1980":
                assert result == "Pimenta"
            if code == "pt-BR" and key == "0:4429":
                assert result == "Pimenteira"
            if code == "pt-BR" and key in {"3:80", "3:85"}:
                assert result == "Praia do Píer"
            if code == "pt-BR" and key == "0:7008":
                assert result == "Colher laranjas sanguíneas"
            if code == "pt-BR" and key in {"0:7060", "0:7064", "0:6862"}:
                assert result == {"0:7060": "Pegar limões-sicilianos", "0:7064": "Pegar limões", "0:6862": "Colher grama"}[key]
            if code == "pt-BR" and key == "0:7124":
                assert result == "Pegar Tangerinas"
            if code == "pt-BR" and key in {"0:3341", "0:3344", "0:3347"}:
                assert result == "Fogueira"
            if code == "pt-BR" and key == "0:5074":
                assert "obra-prima" in result
            if code == "pt-BR" and key == "3:1708":
                assert "suas Sims" in result and "macacão" in result
            if code == "pt-BR" and key == "0:10388":
                assert "<BUTTON_11>" in result and "Nunchuk" not in result
            if code == "pt-BR" and key == "3:1386":
                assert result == "Sobrenome"
            if code == "pt-BR" and key == "3:1855":
                assert "navegar" in result
            if code == "pt-BR" and key == "3:666":
                assert "1 e 2" in result and "1138 KB" in result
            if code == "pt-BR" and key == "3:1735":
                assert all(word in result for word in ("habilidades", "amigos", "humor"))
            if code == "pt-BR" and key == "3:1939":
                assert result == "Requisitos"
            if code == "pt-BR" and key in {"0:6182", "0:6223", "0:6228"}:
                assert result == "Inspecionar"
            if code == "pt-BR" and key == "0:7578":
                assert "barra_de_ambiente" in result
            if code == "pt-BR" and key in {"0:5478", "0:5479", "0:7252", "0:7253", "0:7255", "0:7256", "0:7257", "0:7258"}:
                assert result.startswith("+1 em habilidade.../")
            if code == "pt-BR" and key == "0:7284":
                assert result == "Quero.../Materiais de fabricação"
            if code == "pt-BR" and key == "3:1873":
                assert "janotas pela janela" in result
            if code == "pt-BR" and key == "0:4414":
                assert result == "Arbusto desconhecido"
            if code == "pt-BR" and key == "0:7489":
                assert "seletor de Sims" in result and "<COLOR_FF0B0077>" in result
            if code == "pt-BR" and key == "3:1879":
                assert "pouca esperança" in result
            if code == "pt-BR" and key in {"3:2082", "3:2084"}:
                assert result.startswith("Terreno residencial ")
            if code == "pt-BR" and key in {"3:110", "3:115"}:
                assert result == "Selva da Rocha do Crânio"
            if code == "pt-BR" and key in {"3:116", "3:121", "3:122", "3:127"}:
                assert result == ("Planícies do Rio Oeste" if key in {"3:116", "3:121"} else "Planícies do Rio Leste")
            if code == "pt-BR" and key in {"0:7436", "0:7476", "3:1876"}:
                assert "planícies do rio" in result
            if code == "pt-BR" and key in {"3:140", "3:145"}:
                assert result == "Enseada dos Piratas"
            if code == "pt-BR" and key == "3:1922":
                assert "imediata dela" in result
            if code == "pt-BR" and key in {"0:3705", "0:3708"}:
                assert result == "Penhasco da praia"
            if code == "pt-BR" and key in {"0:3785", "0:3788"}:
                assert result == "Túnel do Crânio"
            if code == "pt-BR" and key == "0:6200":
                assert result == "Remover arbustos espinhosos"
            if code == "pt-BR" and key == "0:9062":
                assert "comida ou amiga" in result
            if code == "pt-BR" and key in {"0:8992", "0:8993"}:
                assert result == "Continuar construindo a canoa"
            if code == "pt-BR" and key in {"0:8995", "0:8996"}:
                assert result == "Continuar construindo a jangada"
            if code == "pt-BR" and key == "3:1886":
                assert result == "Fazer um plantio"
            if code == "pt-BR" and key == "0:7128":
                assert result == "Pegar folhas de ti"
            if code == "pt-BR" and key == "0:3334":
                assert result == "Esta antena parece fazer parte de um rádio de avião."
            if code == "pt-BR" and key == "0:2210":
                assert result == "Bancada de madeira de lei"
            if code == "pt-BR" and key == "0:6957":
                assert result == "Pegar cipós"
            if code == "pt-BR" and key == "0:2139":
                assert result == "O rotim não é o material mais confortável da selva, mas fica bem legal quando trançado!"
            if code == "pt-BR" and key == "0:1950":
                assert result == "Bagre-do-canal"
            if code == "pt-BR" and key in {"0:2190", "0:4061"}:
                assert result == "Concha de berbigão"
            if code == "pt-BR" and key in {"0:3491", "0:3518"}:
                assert result == "Luminária"
            if code == "pt-BR" and key == "0:2048":
                assert result.startswith("Sutiã de coco")
            if code == "pt-BR" and key == "0:7104":
                assert result == "Pegar rotim"
            if code == "pt-BR" and key in {"0:4994", "0:4997"}:
                assert result == "Árvore de ti"
            if code == "pt-BR" and key in {"0:4482", "0:4485"}:
                assert result == "Depósito de argila"
            if code == "pt-BR" and key in {"0:4940", "0:4943"}:
                assert result == "Mamoeiro"
            if code == "pt-BR" and key == "0:7092":
                assert result == "Pegar mamões"
            if code == "pt-BR" and key == "0:7303":
                assert result == "Especial.../Encontrar todos os hieróglifos"
            if code == "pt-BR" and key == "0:3378":
                assert result == "Fragmentos de hieróglifos"
            if code == "pt-BR" and key == "0:6227":
                assert result == "Construir ponte"
            if code == "pt-BR" and key in {"0:6744", "0:6748"}:
                assert result == "Extrair obsidiana"
            if code == "pt-BR" and key in {"0:6872", "0:6937"}:
                assert result == "Colher feijão-de-metro"
            if code == "pt-BR" and key == "0:6952":
                assert result == "Colher cúrcuma"
            if code == "pt-BR" and key == "0:7002":
                assert result == "Pegar favo de mel"
            if code == "pt-BR" and key == "0:6902":
                assert result == "Colher sisal"
            if code == "pt-BR" and key == "0:8998":
                assert result == "Continuar construindo a ponte"
            if code == "pt-BR" and key == "0:3731":
                assert result == "Passagem do cânion"
            if code == "pt-BR" and key in {"0:6216", "0:6218"}:
                assert result == "Construir uma canoa"
            if code == "pt-BR" and key in {"0:6225", "0:8978"}:
                assert result == "Atravessar o abismo"
            if code == "pt-BR" and key == "0:8994":
                assert result == "Continuar construindo o catamarã"
            if code == "pt-BR" and key == "0:9003":
                assert result == "Você encontrou um pedaço do mapa do tesouro!"
            if code == "pt-BR" and key == "0:7567":
                assert "todos os fragmentos dos hieróglifos" in result
            if code == "pt-BR" and key == "0:7048":
                assert result == "Colher pinhões-mansos"
            if code == "pt-BR" and key == "3:2021":
                assert "guerra contra os extraterrestres" in result
            if code == "pt-BR" and key == "3:2199":
                assert result == "Você ainda não encontrou nenhum hieróglifo."
            if code == "pt-BR" and key == "0:7559":
                assert result == "<COLOR_FF0B0077>Novos_planos: roupas de rotim"
            if code == "pt-BR" and key == "0:8617":
                assert all(token in result for token in ("$FoodName", "$Local:0", "$Local:1", "$Local:2"))
            if code == "pt-BR" and key in {"0:2011", "0:2013"}:
                assert "Top de Cipós" in result
            if code == "pt-BR" and key in {"0:2253", "0:2255", "0:2257", "0:2259", "0:2747", "0:2749", "0:2751", "0:2753", "0:2755"}:
                assert "barracos" in result and "cabanas" in result
            if code == "pt-BR" and key == "0:3888":
                assert result == "Toranja"
            if code == "pt-BR" and key == "0:3834":
                assert result == "Pimentão"
            if code == "pt-BR" and key == "0:2149":
                assert "biquíni" in result
            if code == "pt-BR" and key == "0:10395":
                assert "câmera" in result and "<BUTTON_19>" in result and "<BUTTON_1A>" in result
            if code == "pt-BR" and key == "0:10377":
                assert "<BUTTON_1C>" in result and "<BUTTON_1B>" in result
            if code == "pt-BR" and key == "3:1745":
                assert "Preencher cômodo" in result and "<BUTTON_0C>" in result
            if code == "pt-BR" and key == "0:7220":
                assert result == "Usar Papel Higiênico"
            if code == "pt-BR" and key == "0:8726":
                assert "paraquedas" in result and "garotos" in result and "pára-quedas" not in result
            if code == "pt-BR" and key == "0:8649":
                assert "Ativou um portal" in result
            if code == "pt-BR" and key == "3:1125":
                assert "Diretores_de_Desenvolvimento" in result and "Sênior" in result
            if code == "pt-BR" and key == "0:5122":
                assert result.startswith("Não se deixe enganar por esta lança de bambu.")
            if code == "pt-BR" and key == "0:5286":
                assert result == "Conjunto de janelas pré-quebradas por coquetel molotov"
            if code == "pt-BR" and key == "3:243":
                assert result == "Missão: procurar e destruir armas biológicas"
            if code == "pt-BR" and key == "0:6676":
                assert result == "Sem interação"
            if code == "pt-BR" and key == "0:3174":
                assert result == "Texto provisório"
            if code == "pt-BR" and key == "0:5065":
                assert result == "Descrição provisória do machado de metal."
            if code == "pt-BR" and key == "3:1545":
                assert result == "Samoieda"
            if code == "pt-BR" and key == "3:1595":
                assert result == "Bichon Frisé"
            if code == "pt-BR" and key == "3:1677":
                assert "Depuração" in result and "Laranja" in result and "Título" in result
                assert "<PULSE_6833FFFFFF>" in result and "<BUTTON_" not in result
    assert cursor == len(packed)
    for key, n in counts.items():
        assert report["contagem"].get(key, 0) == n
    assert report["contagem"]["originais_nao_vazios"] == 13343
    print(code, sum(g[3] for g in loc.GROUPS), "entradas conferidas,", counts["adaptados"], "adaptadas")
    return report


def run(source):
    with source.open("rb") as stream:
        stream.seek(loc.QUICK)
        arc = stream.read(loc.SIZE)
    assert loc.status("OK", "  ") == "sem_texto"
    assert loc.status("OK", "TEMP") == "provisorio"
    assert loc.status("<size> <#>", "<#>") == "marcadores"
    assert loc.status("$sim:0", "$sim:1") == "marcadores"
    reject(loc.pack, ["x" * 60], 0, 16)
    reject(loc.pack, ["a\0b"], 0, 64)
    reject(loc.localize, arc[:-1], "pt-PT", {})
    reject(loc.localize, bytes([arc[0] ^ 1]) + arc[1:], "pt-PT", {})
    reject(loc.localize, arc, "pt-BR", {"entradas": {"0:10365": "Sem botão"}, "palavras": {}})
    verify(arc, "pt-PT", {})
    report = verify(arc, "pt-BR", json.loads(loc.BR.read_text("utf-8")))
    ledger = json.loads((loc.BR.parent / "revisao-final.json").read_text("utf-8"))
    pending = {f"{group['grupo']}:{n}" for group in report["grupos"] for n in group["revisar"]}
    assert set(ledger["originais_mantidos"]) == pending
    assert dict(Counter(ledger["originais_mantidos"].values())) == ledger["contagem"]
    assert ledger["perfil"] == "SLUS_216.64"


if __name__ == "__main__":
    run(Path(sys.argv[1]))
