from application.services import PatternService
from domain.strategies import GrowingTrianglePatternStrategy
from domain.strategies import CheckerboardPatternStrategy
from domain.strategies import EvenWidthTrianglePatternStrategy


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



