class Event:
    def __init__(self, name):
        self.name = name


class Observer:
    def __init__(self, name):
        self.name = name

    def call(self, event):
        print('{} called to handle {}'.format(self.name, evenst.name))


class Emitter:
    def __init__(self):
        self.observers = []

    def register(self, obs):
        self.observers.append(obs)

    def dispatch(self, event):
        for obs in self.observers:
            obs.call(event)


emitter = Emitter()
observer = Observer('Steve')
emitter.register(observer)
emitter.register(Observer('Alice'))

emitter.dispatch(Event('Jump'))
emitter.dispatch(Event('Run'))
emitter.dispatch(Event('Click'))
emitter.dispatch(Event('Press'))
