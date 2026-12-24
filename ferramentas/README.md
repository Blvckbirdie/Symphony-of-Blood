# Ferramentas de produção

Requisitos: Python 3.10+, só biblioteca padrão. Cânone: Umbra25D v1.1.0,
PC + mobile, 151 fases / 5 estágios, 45 lacaios (9/estágio), 16 chefões,
fatia vertical fases 1–10 com Alaric.

| Ferramenta | O que faz |
|---|---|
| `csv_para_umbra.py` | Valida os CSV e gera JSON determinístico de tuning/dados para o Umbra25D. Linha `pendente` é pulada e relatada; linha `parcial` entra com o `status` preservado. |
| `validar_pacote.py` | Validador das tabelas (usado pelo conversor). Escopo `fatia-vertical` (padrão) ou `completo` (151/16/45/5). ID do elenco provisório supersedido e resíduo Godot (`res://`, `.tscn`) são erro. HP/limiares dos chefões, multi-tick e progressão do cálculo hits × HP (PR 13) são cobrados (TRAV-08/NUM-11). |
| `esquemas.py` | Esquemas/tipos das 7 tabelas CSV canônicas + decisões travadas verificáveis. |
| `exemplos/ok/` | CSV de exemplo válidos (mesmos de `../dados/`). |
| `exemplos/quebrado/` | CSV com erros plantados, para testar o validador (11 erros detectados: ID com acento, ID supersedido, `.tscn`, HP negativo, Ultimate a 80, invocação errada, fraqueza a fogo, lacaio antes da estreia, total de onda, poção fora dos 35% em `progressao.csv`). |
| `exemplos-saida-ok/` | Saída real gerada dos exemplos ok (6 JSON + manifesto `.geracao.json`). |

```bash
# exemplo ok: exit 0, 6 JSON gerados
python3 ferramentas/csv_para_umbra.py dados /tmp/bs-umbra
# exemplo quebrado: exit 1, 11 erros detectados, nada é escrito
python3 ferramentas/csv_para_umbra.py ferramentas/exemplos/quebrado /tmp/bs-umbra
# validador sozinho (fatia vertical / jogo completo)
python3 ferramentas/validar_pacote.py dados
python3 ferramentas/validar_pacote.py dados --escopo completo
```

Não editar JSON gerado à mão: o manifesto `.geracao.json` detecta e recusa
sobrescrever sem `--forcar` — ajuste sempre no CSV. `.uscene` ainda não é
gerada: sintaxe a confirmar no repo do motor (Marco 0); colunas de cena
ficam vazias até lá, sem caminho inventado.

Recalibrar HP de chefão depois do playtest: atualizar `dados/chefoes.csv` e
a tabela `CHEFOES_HP_LIMIARES` em `esquemas.py` juntos, mexendo só no HP
(regra do cálculo hits × HP, PR 13).
