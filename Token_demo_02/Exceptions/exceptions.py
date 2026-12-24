class UserAlreadyExistsException(Exception):
    def __init__(self,username):
        self.username = username

class UserNotFoundException(Exception):
    def __init__(self,username):
        self.username = username


class InvalidCredentialsException(Exception):
    def __init__(self,userdata):
        self.userdata = userdata


