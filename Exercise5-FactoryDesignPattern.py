class Action:
    def do(action):
        if action == 'push':
            return Push()
        elif action == 'pull':
            return Pull()

    do = staticmethod(do)


class Push(Action):
    def act(self):
        print('Pushing!')


class Pull(Action):
    def act(self):
        print('Pulling!')


action = Action.do('push')
action.act()

action = Action.do('pull')
action.act()
