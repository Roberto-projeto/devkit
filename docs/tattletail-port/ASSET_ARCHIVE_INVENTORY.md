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

## Índice estrutural dos arquivos serializados

Também foi executado [`index_unity55.py`](../../tools/tattletail-audit/index_unity55.py), um leitor de metadados Unity 5.5 / SerializedFile v17, implementado com a biblioteca padrão. Ele percorreu **34 arquivos serializados** (16 `level`, 16 `sharedassets`, `resources.assets` e `globalgamemanagers.assets`) e contou **18.235 objetos nas 16 cenas/níveis**, incluindo **792 instâncias `MonoBehaviour`**.

Classes mais numerosas nas cenas/níveis:

| Classe Unity | Quantidade |
|---|---:|
| GameObject | 4.369 |
| Transform | 4.261 |
| MeshFilter | 3.039 |
| MeshRenderer | 3.001 |
| MeshCollider | 812 |
| MonoBehaviour | 792 |
| BoxCollider | 670 |
| Rigidbody | 458 |

Níveis com mais objetos: `level2` (4.129), `level4` (3.778), `level13` (2.961), `level11` (2.258) e `level12` (1.560). `globalgamemanagers.assets` contém 449 objetos `MonoScript`, que serão úteis para ligar componentes serializados às classes gerenciadas originais.

## Limite deste inventário

O índice lê cabeçalhos, tabelas de tipos e tabelas de objetos; ele não extrai payloads de meshes, texturas, áudio, nem reconstrói nomes de GameObjects, hierarquias ou cenas renderizáveis. Os 792 `MonoBehaviour` são instâncias serializadas, não 792 classes únicas.

A etapa seguinte já avançou: [`extract_monoscripts.py`](../../tools/tattletail-audit/extract_monoscripts.py) decodifica os 449 objetos `MonoScript` de `globalgamemanagers.assets` e identifica **183 classes em `Assembly-CSharp.dll`** e **137 em `Assembly-CSharp-firstpass.dll`**. Entre as classes originais do jogo confirmadas estão `GameManager`, `SceneLoader`, `FirstPersonController`, `PlayerActionController`, `TattletailController`, `TattletailNeeds`, `Mama`, `MamaManager`, `MamaSpawner`, `QuestInteractable`, `LevelFlow`, `AudioController`, `FlashlightController`, `Interactable`, `Interactions`, `MainMenu`, `PlayerSpawn` e `TattletailAnimator`. Isso confirma que o pacote inclui metadados de scripts do jogo, mas ainda não revela os corpos dos métodos nem associa cada componente de cena à sua classe.
