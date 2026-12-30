from sqlalchemy import select, func
from sqlalchemy.orm import Session

from src.models.jogador_model import JogadorDeCampo, GuardaRedes, JogadorModel


class JogadorRepository:
    def __init__(self, session: Session):
        self.session = session

    def novo_jogador_campo(self, nome: str, numero: int, equipa_id: int, posicao: str = "jogador_campo") -> JogadorDeCampo:
        novo = JogadorDeCampo(nome=nome, numero=numero, equipa_id=equipa_id, posicao=posicao)
        self.session.add(novo)
        return novo

    def novo_guarda_redes(self, nome: str, numero: int, equipa_id: int, posicao: str = "guarda_redes") -> GuardaRedes:
        novo = GuardaRedes(nome=nome, numero=numero, equipa_id=equipa_id, posicao=posicao)
        self.session.add(novo)
        return novo

    def obter_jogador_por_nome(self, nome: str) -> JogadorModel | None:
        comando = select(JogadorModel).where(JogadorModel.nome == nome)
        return self.session.scalars(comando).one_or_none()

    def obter_jogador_por_id(self, jogador_id: int) -> JogadorModel | None:
        return self.session.get(JogadorModel, jogador_id)

    def editar_jogador(self, dados: dict, nome: str) -> JogadorModel:
        jogador = self.obter_jogador_por_nome(nome)

        for chave, valor in dados.items():
            setattr(jogador, chave, valor)

        return jogador

    def apagar_jogador(self, nome: str) -> None:
        jogador = self.obter_jogador_por_nome(nome)
        self.session.delete(jogador)

    def jogador_com_mais_golos(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.golos)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.golos == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_x_melhores_marcadores(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.golos.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_mais_assistencias(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.assistencias)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.assistencias == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_x_melhores_assistentes(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.assistencias.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_mais_recuperacoes_bola(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.recuperacoes_bola)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.recuperacoes_bola == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def jogador_com_menos_perdas_bola(self) -> list[JogadorDeCampo]:
        minimo = self.session.scalar(select(func.min(JogadorDeCampo.perdas_bola)))
        if minimo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.perdas_bola == minimo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_jogadores_com_mais_recuperacoes_bola(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.recuperacoes_bola.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def lista_jogadores_com_menos_perdas_bola(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.perdas_bola.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_melhor_plus_minus(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.plus_minus)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.plus_minus == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_x_jogadores_com_maior_plus_minus(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.plus_minus.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_menos_faltas(self) -> list[JogadorDeCampo]:
        minimo = self.session.scalar(select(func.min(JogadorDeCampo.faltas)))
        if minimo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.faltas == minimo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_x_jogadores_com_menos_faltas(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.faltas.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def guarda_redes_com_mais_defesas(self) -> list[GuardaRedes]:
        maximo = self.session.scalar(select(func.max(GuardaRedes.defesas)))
        if maximo is None:
            return []
        comando = select(GuardaRedes).where(GuardaRedes.defesas == maximo).order_by(GuardaRedes.nome.asc())
        return list(self.session.scalars(comando).all())

    def guarda_redes_com_menos_golos_sofridos(self) -> list[GuardaRedes]:
        minimo = self.session.scalar(select(func.min(GuardaRedes.golos_sofridos)))
        if minimo is None:
            return []
        comando = select(GuardaRedes).where(GuardaRedes.golos_sofridos == minimo).order_by(GuardaRedes.nome.asc())
        return list(self.session.scalars(comando).all())

    def guarda_redes_com_mais_bolas_paradas_defendidas(self) -> list[GuardaRedes]:
        maximo = self.session.scalar(select(func.max(GuardaRedes.bolas_paradas_defendidas)))
        if maximo is None:
            return []
        comando = select(GuardaRedes).where(GuardaRedes.bolas_paradas_defendidas == maximo).order_by(GuardaRedes.nome.asc())
        return list(self.session.scalars(comando).all())

    def guarda_redes_com_menos_bolas_paradas_sofridas(self) -> list[GuardaRedes]:
        minimo = self.session.scalar(select(func.min(GuardaRedes.bolas_paradas_sofridas)))
        if minimo is None:
            return []
        comando = select(GuardaRedes).where(GuardaRedes.bolas_paradas_sofridas == minimo).order_by(GuardaRedes.nome.asc())
        return list(self.session.scalars(comando).all())

    def lista_x_guarda_redes_com_mais_defesas(self, limite: int = 10) -> list[GuardaRedes]:
        comando = select(GuardaRedes).order_by(GuardaRedes.defesas.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def lista_x_guarda_redes_com_menos_golos_sofridos(self, limite: int = 10) -> list[GuardaRedes]:
        comando = select(GuardaRedes).order_by(GuardaRedes.golos_sofridos.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def lista_x_guarda_redes_com_mais_bolas_paradas_defendidas(self, limite: int = 10) -> list[GuardaRedes]:
        comando = select(GuardaRedes).order_by(GuardaRedes.bolas_paradas_defendidas.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def lista_x_guarda_redes_com_menos_bolas_paradas_sofridas(self, limite: int = 10) -> list[GuardaRedes]:
        comando = select(GuardaRedes).order_by(GuardaRedes.bolas_paradas_sofridas.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_mais_minutos(self) -> list[JogadorModel]:
        maximo = self.session.scalar(select(func.max(JogadorModel.minutos)))
        if maximo is None:
            return []
        comando = select(JogadorModel).where(JogadorModel.minutos == maximo).order_by(JogadorModel.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_com_mais_minutos(self, limite: int = 10) -> list[JogadorModel]:
        comando = select(JogadorModel).order_by(JogadorModel.minutos.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_de_campo_com_mais_minutos(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.minutos)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.minutos == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_de_campo_com_mais_minutos(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.minutos.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_menos_azuis(self) -> list[JogadorModel]:
        minimo = self.session.scalar(select(func.min(JogadorModel.azuis)))
        if minimo is None:
            return []
        comando = select(JogadorModel).where(JogadorModel.azuis == minimo).order_by(JogadorModel.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_com_menos_azuis(self, limite: int = 10) -> list[JogadorModel]:
        comando = select(JogadorModel).order_by(JogadorModel.azuis.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_de_campo_com_menos_azuis(self) -> list[JogadorDeCampo]:
        minimo = self.session.scalar(select(func.min(JogadorDeCampo.azuis)))
        if minimo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.azuis == minimo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_de_campo_com_menos_azuis(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.azuis.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_menos_amarelos(self) -> list[JogadorModel]:
        minimo = self.session.scalar(select(func.min(JogadorModel.amarelos)))
        if minimo is None:
            return []
        comando = select(JogadorModel).where(JogadorModel.amarelos == minimo).order_by(JogadorModel.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_com_menos_amarelos(self, limite: int = 10) -> list[JogadorModel]:
        comando = select(JogadorModel).order_by(JogadorModel.amarelos.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_de_campo_com_menos_amarelos(self) -> list[JogadorDeCampo]:
        minimo = self.session.scalar(select(func.min(JogadorDeCampo.amarelos)))
        if minimo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.amarelos == minimo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_de_campo_com_menos_amarelos(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.amarelos.asc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_com_mais_5_iniciais(self) -> list[JogadorModel]:
        maximo = self.session.scalar(select(func.max(JogadorModel.cinco_inicial)))
        if maximo is None:
            return []
        comando = select(JogadorModel).where(JogadorModel.cinco_inicial == maximo).order_by(JogadorModel.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_com_mais_5_iniciais(self, limite: int = 10) -> list[JogadorModel]:
        comando = select(JogadorModel).order_by(JogadorModel.cinco_inicial.desc()).limit(limite)
        return list(self.session.scalars(comando).all())

    def jogador_de_campo_com_mais_5_iniciais(self) -> list[JogadorDeCampo]:
        maximo = self.session.scalar(select(func.max(JogadorDeCampo.cinco_inicial)))
        if maximo is None:
            return []
        comando = select(JogadorDeCampo).where(JogadorDeCampo.cinco_inicial == maximo).order_by(JogadorDeCampo.nome.asc())
        return list(self.session.scalars(comando).all())

    def x_jogadores_de_campo_com_mais_5_iniciais(self, limite: int = 10) -> list[JogadorDeCampo]:
        comando = select(JogadorDeCampo).order_by(JogadorDeCampo.cinco_inicial.desc()).limit(limite)
        return list(self.session.scalars(comando).all())