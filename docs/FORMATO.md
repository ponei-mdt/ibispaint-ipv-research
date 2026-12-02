# Formato IPV — Documentação Experimental

> Pesquisa independente de engenharia reversa do formato IPV utilizado pelo ibisPaint. Esta documentação não é oficial e as descobertas podem variar conforme a versão do aplicativo.

## 1. Introdução

O formato IPV armazena projetos de desenho do ibisPaint, incluindo informações relacionadas a pinceladas, coordenadas, cores e reprodução do processo de desenho (timelapse).

Os experimentos demonstraram que é possível modificar operações de desenho e gerar novas pinceladas reproduzíveis no aplicativo.

## 2. Registros de coordenadas

Foram identificadas duas assinaturas de registros de pontos:

- E8 02 00 03 01
- E4 02 00 03 01

O comprimento do registro é representado por um inteiro de 32 bits big-endian, localizado no deslocamento +5 em relação ao início do registro.

Nas amostras estudadas, os comprimentos observados foram 16 e 20 bytes.

As coordenadas X e Y foram encontradas como valores float32 big-endian nos deslocamentos +17 e +21.

Exemplo em Python:

```python
import struct

struct.pack_into(">ff", dados, offset + 17, x, y)
```

Os offsets absolutos variam entre arquivos. Não se deve modificar um arquivo arbitrário usando posições fixas.

## 3. Cores das pinceladas

Foi observado o padrão hexadecimal:

```text
70 02 RR GG BB FF
```

Modificar os bytes RGB permitiu gerar pinceladas de cores diferentes em experimentos controlados.

Esse padrão deve ser interpretado no contexto de uma operação, evitando substituições indiscriminadas.

## 4. Tamanho do pincel

Um marcador candidato identificado foi:

```text
01 00 02 02 00 00 01 70
```

Em amostras estudadas, um float32 big-endian no deslocamento +20 em relação ao marcador respondeu a alterações do tamanho do pincel.

```python
import struct

tamanho = struct.unpack_from(">f", dados, offset_marcador + 20)[0]
```

Os testes com valores 1.0, 3.0 e 6.0 produziram espessuras visivelmente diferentes.

O valor representa o tamanho configurado no aplicativo, não necessariamente uma largura física exata em pixels.

## 5. Duplicação de operações

A duplicação de uma operação completa de pincelada permitiu criar novas pinceladas reproduzíveis no timelapse.

Uma operação observada tinha 1162 bytes, mas esse comprimento não deve ser considerado universal.

É importante ajustar o ponto inicial e os demais pontos da trajetória. Caso contrário, podem surgir linhas diagonais inesperadas.

## 6. Resolução do projeto

Experimentos mostraram que determinados campos binários de dimensões podem ser alterados.

Foram testados projetos com resoluções maiores, incluindo Full HD e 4K.

Algumas alterações foram confirmadas tanto no editor quanto na reprodução do timelapse.

A estrutura completa dos campos de resolução ainda exige investigação.

## 7. Miniatura, raster e timelapse

O timelapse e a imagem exibida no editor nem sempre são atualizados conjuntamente.

Um arquivo pode apresentar uma miniatura modificada enquanto a tela de edição permanece vazia.

Portanto, um projeto só deve ser considerado validado após testar:

- Abertura no aplicativo.
- Conteúdo no editor.
- Miniatura.
- Reprodução do timelapse.
- Estabilidade e salvamento.

## 8. Experimentos de desenho

Foram realizados experimentos com corações, flores e reconstrução de uma ficha de personagem.

O experimento IPV 38 utilizou canvas 800 × 800, pincel configurado em 1.0 e aproximadamente 42 mil operações de desenho.

O resultado foi avaliado positivamente em teste manual, mas ainda não representa reconstrução perfeita da imagem original.

## 9. Limitações e pesquisas futuras

Permanecem em investigação:

- Estrutura completa dos arquivos IPV.
- Camadas e composição.
- Opacidade e pressão.
- Timestamps e duração das pinceladas.
- Undo e Redo.
- Atualização consistente do raster.
- Compatibilidade entre versões do ibisPaint.
- Reconstrução eficiente de desenhos complexos.

## 10. Aviso

Este projeto é independente, experimental e não possui vínculo oficial com o ibisPaint.

Faça backup dos arquivos originais antes de realizar modificações.

As descobertas devem ser reproduzidas e verificadas antes de serem utilizadas em ferramentas de produção.
