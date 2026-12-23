class AutenticacaoError(Exception):
    pass

class TokenInvalidoError(AutenticacaoError):
    pass

class PermissaoNegadaError(AutenticacaoError):
    pass

class CredenciaisInvalidas(AutenticacaoError):
    pass

class DemasiadasTentativasLogin(Exception):
    pass

class UtilizadorNaoEncontradoError(Exception):
    pass

class NomeCampeonatoJaExisteError(Exception):
    pass

class CampeonatoNaoExisteError(Exception):
    pass

class EquipaNaoExisteError(Exception):
    pass

class JogadorNaoExisteError(Exception):
    pass

class JogoNaoExisteError(Exception):
    pass

class EstatisticaNaoExisteError(Exception):
    pass

class EstatisticaJaExisteError(Exception):
    pass

class JogadorNaoPertenceAoJogoError(Exception):
    pass