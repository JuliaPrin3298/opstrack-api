def test_raiz_informa_servico_online(client):
    resposta = client.get('/')

    assert resposta.status_code == 200
    assert resposta.get_json() == {'status': 'active'}


def test_status_retorna_ok(client):
    resposta = client.get('/status')

    assert resposta.status_code == 200
    assert resposta.get_json()['status'] == 'active'


def test_tickets_retorna_lista_com_id_e_titulo(client):
    resposta = client.get('/tickets')

    assert resposta.status_code == 200

    tickets = resposta.get_json()

    assert isinstance(tickets, list)
    assert len(tickets) == 3
    assert tickets[0]['id'] == 1
    assert tickets[0]['titulo'] == 'Erro no login'


def test_sobre_retorna_informacoes_da_api(client):
    resposta = client.get('/sobre')

    assert resposta.status_code == 200
    assert resposta.get_json()['nome'] == 'Minha API'
    assert resposta.get_json()['versao'] == '1.0.0'


def test_rota_inexistente_retorna_404(client):
    resposta = client.get('/nao-existe')

    assert resposta.status_code == 404
    