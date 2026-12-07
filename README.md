# Auditoria de rede doméstica em Python

Projeto prático do plano de estudos de cibersegurança — terceiro
projeto do portfólio, feito em versões pequenas e publicado no GitHub,
uma por sessão de sábado. É o mesmo formato do analisador de logs:
um script simples, um arquivo de exemplo e um relatório na tela.

## O que faz (v1)

Lê um arquivo de configuração de exemplo (`rede-exemplo.csv`, uma
linha por item, com as colunas `item`, `valor` e `esperado`) e compara
cada valor com o valor seguro esperado. Para cada item, mostra:

- **PASS** — está como o esperado, seguro.
- **ATENÇÃO** — está fora do esperado, mas não é o mais grave.
- **RISCO** — está fora do esperado num item crítico (criptografia,
  senha do admin, administração remota ou WPS).

No final, mostra o resumo: quantos itens foram verificados e quantos
caíram em cada resultado.

É o tipo de tarefa real de um analista júnior e de um freela de suporte
e segurança: olhar a configuração da rede, achar o que está inseguro
e mostrar o que precisa ser corrigido primeiro.

## Como rodar

Entre na pasta do projeto e rode:

```bash
python auditoria.py
```

Precisa só do Python 3 instalado, sem nenhuma biblioteca extra.
Roda até num PC simples — não precisa de máquina forte.

## Exemplo de saída

```
=== Auditoria de rede doméstica — v1 ===
Lendo: rede-exemplo.csv

[PASS] criptografia_wifi: WPA2 (esperado: WPA2 ou WPA3)
[PASS] senha_admin: alterada (esperado: alterada)
[RISCO] wps: ativado (esperado: desativado)
[ATENÇÃO] upnp: ativado (esperado: desativado)
[PASS] administracao_remota: desativada (esperado: desativada)
[PASS] rede_convidados: separada (esperado: separada)
[PASS] firmware: atualizado (esperado: atualizado)
[PASS] canal_5ghz: 44 (esperado: 36 ou 44)
[PASS] ssid_broadcast: ativado (esperado: ativado)
[PASS] senha_wifi: forte (esperado: forte)

Total de itens verificados: 10
PASS: 8
ATENÇÃO: 1
RISCO: 1

Há itens de RISCO: corrija esses primeiro.
```

No exemplo, 2 itens estão inseguros de propósito, para o relatório
mostrar como ficam ATENÇÃO e RISCO: o WPS está ativado (RISCO) e o
UPnP está ativado (ATENÇÃO). O resto está dentro do esperado.

> Observação: esconder o nome da rede (SSID) não é segurança de
> verdade — qualquer um com uma ferramenta simples ainda vê a rede.
> Por isso, nesta v1, o SSID visível não é tratado como problema.
> O que protege mesmo é a criptografia WPA2/WPA3 e uma senha forte.

## O que aprendi (v1)

- Ler arquivos CSV em Python (`csv`, `DictReader`)
- Comparar um valor com uma lista de valores esperados (`in`, `split`)
- Separar o que é RISCO do que é só ATENÇÃO, com uma lista de itens
  críticos
- Contar os resultados e mostrar um resumo no final

## Próximas versões

- **v2:** rodar verificações reais na rede do próprio PC (ex.: ping
  no roteador e na internet, ver a rede Wi-Fi conectada)
- **v3:** salvar o relatório em `relatorio.md`, com a data e as
  recomendações de correção para cada item fora do esperado
- **v4:** guia completo de hardening da rede doméstica, com o passo a
  passo de cada correção e prints

Veja também o `CHECKLIST.md`, com a lista prática de hardening para
conferir numa rede de verdade.

## Regras do projeto

- Só uso configuração de exemplo, gerada por mim. Nunca senhas reais,
  credenciais do roteador ou dados da rede de verdade.
- Um commit por sessão de sábado, com mensagem clara
  (ex.: `v1 - auditoria de rede com CSV de exemplo`).
- Se travar em algo, anoto o erro e a solução aqui — isso mostra método.
