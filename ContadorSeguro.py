class ContadorSeguro:
    def __init__(self):
        self._n = 0

    @property
    def n(self):
        return self._n
    
    def inc(self):
        self._n+=1
        self.__log()

    def __log(self):
        print("tick")