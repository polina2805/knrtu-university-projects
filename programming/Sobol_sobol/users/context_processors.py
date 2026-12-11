from sobol.views import menu 


def get_women_context(request):
    """
    Контекстный процессор: передаёт главное меню во ВСЕ шаблоны.
    Возвращает словарь, который автоматически добавляется в context.
    """
    return {'mainmenu': menu}