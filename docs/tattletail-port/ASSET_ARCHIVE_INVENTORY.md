# Inventário do `_Data` original

Arquivo analisado: `tattletailWindows_Data.zip`, fornecido nesta conversa. Os arquivos originais não foram copiados para este repositório.

## Verificação do arquivo

- Entradas: **350 arquivos**.
- Tamanho descompactado: **244.014.068 bytes** (aprox. 232,8 MiB).
- Tamanho compactado: **156.457.617 bytes** (aprox. 149,2 MiB).
- Integridade ZIP: **CRC de todas as entradas verificado sem erros** (`ZipFile.testzip()` retornou `None`).
- Ferramenta reprodutível: [`inventory_archive.py`](../../tools/tattletail-audit/inventory_archive.py), usa apenas a biblioteca padrão do Python.

## Grupos relevantes

| Grupo | Arquivos | Tamanho descompactado |
|---|---:|---:|
| `Managed` | 11 | 7.105.006 bytes |
| `Mono` | 12 | 2.735.829 bytes |
| `Plugins` | 2 | 319.168 bytes |
| `GI` | 262 | 10.890.005 bytes |

## Arquivos de conteúdo Unity

- `level0` até `level15`: 16 arquivos de nível; `level2` tem 14.187.244 bytes e `level4` tem 14.316.384 bytes.
- `resources.assets`: 22.239.488 bytes.
- `resources.resource`: 53.627.296 bytes.
- `sharedassets2.assets`: 10.498.828 bytes.
- `sharedassets2.assets.resS`: 53.058.184 bytes.
- `sharedassets11.assets.resS`: 17.258.200 bytes.
- `globalgamemanagers.assets` e seu arquivo de recursos externo também estão presentes.

## Assemblies e bibliotecas nativas encontradas

- `Managed/Assembly-CSharp.dll` — 438.784 bytes.
- `Managed/Assembly-CSharp-firstpass.dll` — 402.944 bytes.
- `Managed/UnityEngine.dll` — 1.200.128 bytes.
- `Managed/UnityEngine.UI.dll` — 242.688 bytes.
- `Managed/UnityEngine.Networking.dll` — 251.392 bytes.
- `Managed/mscorlib.dll` — 2.497.024 bytes.
- `Mono/mono.dll` — 2.115.008 bytes.
- `Plugins/CSteamworks.dll` e `Plugins/steam_api.dll` — dependências Steam nativas do build Windows; precisam de análise separada e não podem ser presumidas compatíveis com Xbox 360.

O log em `output_log.txt` registra Unity `5.5.0f3`, Direct3D 11 no PC e o carregamento das assemblies gerenciadas listadas acima.

## Limite deste inventário

O relatório confirma presença, tamanhos e integridade do ZIP. Não extraiu ainda nomes de objetos, cenas, meshes, texturas, áudio ou hierarquias internas dos arquivos serializados Unity. A próxima etapa de conteúdo é executar uma ferramenta de leitura de assets compatível com Unity 5.5 e gerar um catálogo de objetos por `level`/`sharedassets`; isso é diferente de já ter decodificado os mapas.
