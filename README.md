FAZENDO DOWNLOAD DO INSTALADOR & INICIANDO A PRIMEIRA INSTALAÇÃO (USAR SOMENTE PARA PRIMEIRA INSTALAÇÃO):

```bash
sudo apt install -y git && git clone https://github.com/weliton2k/installsaaskanbanit.git install && sudo chmod -R 777 ./install && cd ./install && sudo ./install_primaria
```

ACESSANDO DIRETORIO DO INSTALADOR & INICIANDO INSTALAÇÕES ADICIONAIS (USAR ESTE COMANDO PARA SEGUNDA OU MAIS INSTALAÇÃO:
```bash
cd && cd ./install && sudo ./install_instancia
```


## Agente de atendimento da Clínica Paulista

Foi adicionado o script `agente_clinica_paulista.py`, um agente de orientação inicial para clientes.

Executar:

```bash
python3 agente_clinica_paulista.py
```

O agente orienta sobre:
- agendamento de consultas;
- exames e preparo;
- convênios e atendimento particular;
- especialidades;
- documentos necessários.
