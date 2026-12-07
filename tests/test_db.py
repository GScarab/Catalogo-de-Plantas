from sqlalchemy import select

from fast_zero.models import Planta


def test_deve_criar_uma_planta_no_banco(session):
    nova_planta = Planta(
        nome='Samambaia',
        especie='Nephrolepis exaltata',
        frequencia_rega='3 vezes por semana',
        local='Sala',
    )

    session.add(nova_planta)
    session.commit()
    session.refresh(nova_planta)

    planta = session.scalar(select(Planta).where(Planta.nome == 'Samambaia'))

    assert planta is not None
    assert planta.id == 1
    assert planta.nome == 'Samambaia'
    assert planta.especie == 'Nephrolepis exaltata'
    assert planta.created_at is not None
