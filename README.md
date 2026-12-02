# ibisPaint IPV Research — pesquisa experimental do formato `.ipv`

> **Projeto independente, não oficial.** Não é afiliado, endossado ou mantido pelo ibisPaint. Documentação de engenharia reversa obtida por comparação de arquivos e testes manuais no aplicativo Android. **Não é uma especificação completa**.

## Objetivo

Registrar resultados reproduzíveis de experimentos com arquivos de projeto `.ipv`, principalmente operações de pincel, coordenadas, cor, tamanho e histórico de reprodução (timelapse). A pesquisa procura possibilitar ferramentas de inspeção, testes de compatibilidade e geração experimental de trajetórias de desenho.

## Principais descobertas

| Componente | Observação | Confiança |
|---|---|---|
| Coordenadas | Dois `float32` big-endian em `offset_do_registro + 17` nos registros de ponto identificados | Alta para as amostras testadas |
| Registro de ponto | Prefixos `E8 02 00 03 01` / `E4 02 00 03 01`, com comprimento em `+5:+9` (BE), observado `16` ou `20`; passo `12 + comprimento` | Alta para as amostras testadas |
| Cor | `70 02 R G B FF` nas operações observadas | Alta para os testes de cor |
| Tamanho do pincel | Marcador `01 00 02 02 00 00 01 70`, com candidato `float32` BE em `+20` | Alta para **controle relativo**; equivalência exata com pixels ainda não aferida |
| Operação completa | Duplicar uma operação observada de 1.162 bytes adicionou uma pincelada ao timelapse | Alta **somente para a amostra** |
| Dimensões | Modificações experimentais em campos de dimensão permitiram canvas maior em testes manuais | Moderada; offsets variam por arquivo |
| Preview / editor | A edição de trajetória não atualiza necessariamente o raster, miniatura ou o estado visual do editor | Confirmado em experimentos; comportamento depende do arquivo |

## Estado atual

A sequência de experimentos chegou ao **IPV 38**: uma ficha colorida de personagem foi reproduzida em um canvas 800×800 com tamanho de pincel configurado como `1.0` e 42.018 operações. O usuário testou o resultado no ibisPaint e o considerou bom. Isso **não** demonstra reconstrução perfeita, nem compatibilidade universal.

### Ferramentas incluídas

- [`tools/inspect_ipv.py`](tools/inspect_ipv.py): inventário de assinaturas e candidatos de pincel, sem modificar o arquivo.
- [`tools/patch_brush_size.py`](tools/patch_brush_size.py): gera uma **cópia** com tamanho de pincel alterado nos registros reconhecidos; tem modo de inspeção e exige confirmação para escrita.
- [`docs/FORMATO.md`](docs/FORMATO.md): mapa de estruturas, exemplos hexadecimais, limitações.
- [`docs/EXPERIMENTOS.md`](docs/EXPERIMENTOS.md): linha do tempo dos testes 01–38.
- [`docs/REPRODUCAO.md`](docs/REPRODUCAO.md): protocolo de teste controlado.
- [`docs/ETICA_E_SEGURANCA.md`](docs/ETICA_E_SEGURANCA.md): privacidade, propriedade intelectual e backups.

## Início rápido

Requer Python 3.10+; ferramentas básicas usam somente a biblioteca padrão.

```bash
python tools/inspect_ipv.py caminho/arquivo.ipv
python tools/patch_brush_size.py caminho/arquivo.ipv --size 1.5 --output copia.ipv --dry-run
python tools/patch_brush_size.py caminho/arquivo.ipv --size 1.5 --output copia.ipv --write
```

**Atenção:** os offsets e marcadores são heurísticos. Um `.ipv` diferente pode ter outras estruturas. Não sobrescreva originais. Um arquivo modificado pode falhar ao abrir, perder dados ou produzir timelapse inconsistente.

## Como contribuir

Envie resultados de experimentos controlados com versões do aplicativo, dimensões, configurações de pincel, comparação antes/depois, hash SHA-256 e observações. Não publique desenhos privados ou arquivos de terceiros sem permissão. Consulte [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licença

Documentação e scripts originais deste repositório sob licença MIT (ver `LICENSE`). A licença **não** se estende ao ibisPaint, seus arquivos internos, desenhos do usuário ou materiais de terceiros.
