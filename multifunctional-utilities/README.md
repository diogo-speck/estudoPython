# multifunctional-utilities

Coleção de utilitários em Python, cada um em um único script. Rode com `python <script>.py` a partir da raiz do repositório (os scripts de `procurarArquivos/` esperam esse caminho).

## Scripts

| Script | O que faz | Dependências |
| --- | --- | --- |
| `baixarVideoURL.py` | Baixa um vídeo do YouTube ou só o áudio, perguntando antes qual dos dois. | `yt_dlp` |
| `calculadoraDeMP.py` | Calcula a média ponderada da M1 a partir de 3 notas e seus pesos (soma 10) e diz se passou. | nenhuma (só biblioteca padrão) |
| `conversorDeBases.py` | Menu interativo para converter entre decimal, binário, octal, hexadecimal e ASCII (inclui uma opção de "criptografia" de texto em binário). | nenhuma (só biblioteca padrão; precisa de Python 3.10+) |
| `diogAI.py` | Assistente por voz ou texto com o Gemini: transcreve a fala com Whisper, responde por voz e executa comandos locais (abrir YouTube, Google, Bloco de Notas e Calculadora). | `python-dotenv`, `google-genai`, `sounddevice`, `scipy`, `openai-whisper`, `pyttsx3`; precisa de `GEMINI_API_KEY` no `.env` |
| `internet-test.py` | Mede download, upload e ping da conexão. | `speedtest` |
| `portasLogicas.py` | Calculadora booleana interativa em português (AND, OR, NOT, NAND, NOR, XOR, XNOR); é o script que o devcontainer abre com Streamlit. | nenhuma (só biblioteca padrão) |

## Subpastas

### `procurarArquivos/`

- `conferirListaDeIPs.py` — lê um `.txt` com endereços IP e separa os válidos dos inválidos em um arquivo `<nome>Validados.txt`. Sem dependências externas.
- `lerDiskEmpresa.py` — lê um `.txt` com usuários e uso de disco e gera um relatório com espaço usado em MB, % do uso, total e média. Sem dependências externas.
- `salvarTexto.py` — converte arquivos `.txt`, `.json`, `.xml`, `.csv` ou `.xlsx` para `.txt`. Depende de `openpyxl` para ler planilhas.

### `vagasLinkedin/`

- `verificadorDeVagas.py` — esboço de uma ideia futura (ler e-mails de vagas do LinkedIn, verificar se a vaga expirou ou tem candidatura simplificada e aplicar automaticamente); ainda não tem código executável, só a descrição da ideia e os imports planejados.
- `tabela.sql` — tabela SQLite (`vagas`) para guardar as vagas encontradas: url, empresa, cargo, data, candidatura simplificada e se já foi processada.
