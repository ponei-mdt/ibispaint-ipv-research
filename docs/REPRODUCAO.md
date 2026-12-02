# Reprodução e Validação dos Experimentos IPV

> Guia de pesquisa independente para reproduzir experimentos com arquivos IPV do ibisPaint. Os procedimentos são experimentais e não garantem compatibilidade com todas as versões do aplicativo.

## 1. Objetivo

Estabelecer uma metodologia reproduzível para investigar o formato IPV, identificar campos binários e verificar modificações de pinceladas, cores, dimensões e timelapse.

Cada experimento deve modificar o menor número possível de variáveis.

## 2. Preparação

Antes de começar:

1. Crie um projeto simples no ibisPaint.
2. Anote a versão do aplicativo e do Android.
3. Registre as dimensões da tela de desenho.
4. Anote o pincel, seu tamanho e sua cor.
5. Desenhe uma ou mais pinceladas conhecidas.
6. Exporte o projeto em formato IPV.
7. Guarde uma cópia original sem modificações.

É recomendável produzir diferentes amostras, alterando apenas uma característica de cada vez.

## 3. Registro dos arquivos

Calcule o hash SHA-256 de cada arquivo original e modificado.

Exemplo em Python:

```python
from pathlib import Path
import hashlib

data = Path("amostra.ipv").read_bytes()
print(hashlib.sha256(data).hexdigest())
```

O hash permite identificar exatamente qual versão de um arquivo foi utilizada.

## 4. Inspeção binária

Utilize a ferramenta:

```bash
python tools/inspect_ipv.py amostra.ipv
```

O programa procura assinaturas candidatas de registros de pontos, campos relacionados ao pincel e assinaturas PNG.

Os resultados não devem ser interpretados automaticamente como estruturas confirmadas.

## 5. Experimentos com coordenadas

Nas amostras investigadas, coordenadas X e Y foram encontradas como valores float32 big-endian.

Um exemplo de modificação é:

```python
import struct

struct.pack_into(">ff", dados, offset + 17, x, y)
```

O offset precisa ser identificado na amostra específica.

Também é importante verificar o ponto inicial da pincelada para evitar trajetórias inesperadas.

## 6. Experimentos com cores

Foi observado o padrão candidato:

```text
70 02 RR GG BB FF
```

Para validar uma alteração de cor:

1. Crie uma amostra com uma única pincelada.
2. Registre a cor original.
3. Identifique os bytes candidatos.
4. Modifique apenas os componentes RGB.
5. Salve uma nova cópia IPV.
6. Abra no ibisPaint e verifique o timelapse.

Evite substituir todas as ocorrências do padrão sem analisar o contexto.

## 7. Experimentos com tamanho do pincel

A ferramenta patch_brush_size.py permite testar alterações de um campo candidato.

Primeiro, execute uma simulação:

```bash
python tools/patch_brush_size.py amostra.ipv --size 1.0 --output teste.ipv --dry-run
```

Para criar um novo arquivo:

```bash
python tools/patch_brush_size.py amostra.ipv --size 1.0 --output teste.ipv --write
```

Nunca sobrescreva o projeto original.

Os valores 1.0, 3.0 e 6.0 apresentaram diferenças visíveis nos testes anteriores, mas o tamanho configurado não corresponde necessariamente a uma largura física exata em pixels.

## 8. Validação no ibisPaint

Após modificar um arquivo, verifique:

- Se o projeto abre normalmente.
- Se a resolução está correta.
- Se as pinceladas aparecem no timelapse.
- Se as cores e espessuras correspondem ao esperado.
- Se o editor exibe o desenho.
- Se a miniatura corresponde ao conteúdo.
- Se o projeto pode ser salvo novamente.
- Se ocorrem travamentos ou artefatos.

Uma reprodução bem-sucedida no timelapse não garante que o raster do editor esteja correto.

## 9. Modelo de registro experimental

```json
{
  "experimento": "IPV-TESTE-001",
  "versao_ibispaint": "preencher",
  "dispositivo": "preencher",
  "canvas": [800, 800],
  "tamanho_pincel": 1.0,
  "hash_original": "preencher",
  "hash_modificado": "preencher",
  "offsets_modificados": [],
  "editor_abriu": null,
  "timelapse_funcionou": null,
  "miniatura_correta": null,
  "observacoes": ""
}
```

## 10. Boas práticas

- Modifique uma variável por experimento.
- Preserve as amostras originais.
- Documente erros e resultados negativos.
- Compare arquivos de mesma origem.
- Evite utilizar offsets absolutos de outras amostras.
- Diferencie hipóteses de descobertas confirmadas.
- Não publique desenhos ou projetos de terceiros sem autorização.

## 11. Limitações

A estrutura completa do IPV ainda não foi documentada.

Camadas, opacidade, timestamps, pressão, raster, miniaturas, undo/redo e referências internas exigem investigação adicional.

Os resultados podem variar conforme a versão do ibisPaint.

---

Projeto independente ibispaint-ipv-research.
