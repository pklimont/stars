from application.services import PatternService
from domain.strategies import GrowingTrianglePatternStrategy, SymmetricTriangle1PatternStrategy, \
    SymmetricTriangle2PatternStrategy, SeparatedLinesPatternStrategy
from domain.strategies import CheckerboardPatternStrategy
from domain.strategies import EvenWidthTrianglePatternStrategy
from domain.strategies import ParametricEllipseGridPatternStrategy



from infra.renderers import ConsolePatternRenderer

renderer = ConsolePatternRenderer()



strategy = CheckerboardPatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = EvenWidthTrianglePatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = GrowingTrianglePatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = SymmetricTriangle1PatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = SymmetricTriangle2PatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = SeparatedLinesPatternStrategy()
service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")

strategy = ParametricEllipseGridPatternStrategy(
    semi_major_axis=10,
    semi_minor_axis=10
    ,
    steps=360,
)

service = PatternService(strategy=strategy, renderer=renderer)
service.execute()
input("Naciśnij Enter, aby kontynuować...")






