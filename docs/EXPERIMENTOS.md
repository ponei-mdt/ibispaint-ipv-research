# Histórico de Experimentos — Formato IPV

> Pesquisa experimental independente sobre o formato IPV do ibisPaint. Os resultados foram observados em testes práticos e não constituem uma especificação oficial.

## 1. Objetivo

Investigar a estrutura binária dos projetos IPV e descobrir como modificar ou gerar desenhos com pinceladas reais, preservando a possibilidade de reproduzir o processo de criação no timelapse do ibisPaint.

## 2. Primeiras descobertas

Os experimentos iniciais permitiram identificar registros de pontos, coordenadas, cores e operações completas de pinceladas.

A alteração das coordenadas modificou as trajetórias reproduzidas no timelapse.

Também foi observado que modificar os registros de desenho não atualiza necessariamente a miniatura ou o conteúdo rasterizado exibido no editor.

## 3. Experimentos 23–27: desenhos simples

### IPV 23–24 — Coração

Foi criado um coração com três pinceladas. Algumas versões apresentaram linhas diagonais inesperadas.

A correção das coordenadas iniciais das operações resolveu o problema nos testes seguintes.

### IPV 25–26 — Flor

Uma flor foi construída a partir de pinceladas programadas.

A duplicação de uma operação completa permitiu adicionar uma sexta pétala.

### IPV 27 C — Cores

A modificação dos valores RGB nas operações permitiu reproduzir seis pinceladas com cores diferentes.

## 4. Experimentos 28–31: reconstrução de imagens

### IPV 28

Reconstrução da ficha do personagem Goblets utilizando aproximadamente 1.350 marcas.

O timelapse funcionou, mas a imagem ficou grosseira.

### IPV 29

Reconstrução com aproximadamente 8.750 marcas, incluindo uma versão Full HD.

O usuário confirmou a reprodução e o aumento da resolução, mas o desenho permaneceu borrado.

### IPV 30

Teste em 4K com aproximadamente 20.736 marcas.

O resultado ainda apresentava aspecto de mosaico e perda de detalhes.

### IPV 31

Experimentos com pequenas linhas horizontais e alterações de um parâmetro candidato de pressão.

A técnica não reproduzia o movimento artístico desejado.

## 5. Experimentos 32–33: tracing

### IPV 32

Foram gerados contornos que seguiam as formas do desenho.

O arquivo foi reproduzido, mas faltavam as cores.

### IPV 33

Foi testada uma combinação de contornos e pinceladas coloridas.

Persistiram problemas de preenchimento e fidelidade.

## 6. Experimentos 34–35: espessura do pincel

### IPV 34

Cinco linhas foram produzidas com valores diferentes em um campo candidato de pressão.

As espessuras pareceram praticamente iguais no teste visual.

### IPV 35

Foram gerados arquivos com tamanhos configurados de pincel 1.0, 3.0 e 6.0.

O usuário confirmou diferenças visíveis de espessura.

Essa descoberta ajudou a identificar um campo binário relacionado ao tamanho do pincel.

## 7. Experimentos 36–38: pintura e contornos

### IPV 36

Foi testada uma combinação de pintura larga e contornos finos.

O resultado apresentou lacunas e pintura fora dos contornos.

### IPV 37

Canvas de 800 × 800 e pincel configurado em 1.0.

O resultado apresentou manchas escuras, cores incorretas e áreas sem pintura.

### IPV 38

Nova reconstrução da ficha Goblets, com pintura segmentada e contornos finos.

Características registradas:

- Canvas: 800 × 800.
- Pincel configurado: 1.0.
- Aproximadamente 42.018 operações.
- Arquivo com aproximadamente 48,9 MB.
- Pintura realizada antes dos contornos finais.

O usuário confirmou que o resultado ficou bom.

Essa avaliação não significa que a reconstrução seja perfeitamente idêntica à referência original.

## 8. Descobertas principais

1. É possível modificar coordenadas de pinceladas existentes.
2. Operações completas podem ser duplicadas em arquivos compatíveis.
3. É possível alterar as cores das pinceladas.
4. Um campo relacionado ao tamanho do pincel foi identificado experimentalmente.
5. Modificações de resolução funcionaram em amostras testadas.
6. O timelapse pode funcionar mesmo quando o raster do editor não corresponde ao desenho.
7. A reconstrução de imagens complexas exige técnicas melhores de segmentação, preenchimento e tracing.

## 9. Limitações

Os testes não comprovam compatibilidade universal com todas as versões do ibisPaint.

Ainda é necessário investigar camadas, timestamps, opacidade, pressão, miniaturas, raster, referências internas e estrutura global do formato.

## 10. Próximos experimentos

- Melhorar a fidelidade das cores.
- Desenvolver preenchimento por pinceladas mais naturais.
- Reconstruir curvas orgânicas com menos operações.
- Investigar a atualização do raster e da miniatura.
- Criar um parser capaz de validar diferentes arquivos IPV.
- Produzir testes automatizados de integridade.

---

Pesquisa independente desenvolvida por meio de experimentos práticos com arquivos IPV e validação manual no ibisPaint.
