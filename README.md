# Gerador de QR Code

Este aplicativo gera um QR Code a partir de uma URL informada e salva como imagem PNG.

## Como usar

1. Instale o Python 3.10+.
2. Abra o prompt de comando no diretório do projeto.
3. Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

4. Execute o app:

```powershell
python qrcode_generator.py
```

5. Informe a URL e clique em "Gerar QR Code".
6. Escolha onde salvar o arquivo PNG.

## Gerar um `.exe`

Para criar um executável, instale o PyInstaller:

```powershell
python -m pip install pyinstaller
```

Em seguida, execute:

```powershell
pyinstaller --onefile --windowed qrcode_generator.py
```

O executável ficará em `dist\qrcode_generator.exe`.
