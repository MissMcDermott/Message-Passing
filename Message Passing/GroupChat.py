class GroupChat():
    def __init__(self):
        self.users = []
    
    def addUser(self, user):
        self.users.append(user)

    
    def sendMessage(self, sender, message):
        for i in self.users:
            if i.name != sender.name:
                i.receiveMessage(message)

class User:
    def __init__(self, name):
        self.name = name

    def sendMessage(self, message, Chat):
        Chat.sendMessage(self, message)
    
    def receiveMessage(self, message):
        print(message)


alice = User("alice")
bob = User("bob")
christie = User("christie")
dave = User("dave")

chat = GroupChat()

chat.addUser(alice)
chat.addUser(bob)
chat.addUser(christie)
chat.addUser(dave)

alice.sendMessage("Hello World!", chat)