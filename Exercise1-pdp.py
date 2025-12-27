class Department:
    def __init__(self, name):

        self.__name = name
        self.__products = []

    def get_name(self):
        pass

    def get_products(self):
        return self.__products

    def add_product(self, product):
        return self.__products.append(product.get_name())


class Product:
    def __init__(self, name, department):

        self.__name = name
        self.__department = department

        department.add_product(self)

    def get_name(self):
        return self.__name

    def get_department(self):
        return self.__department.get_name()


class Member:

    def __init__(self, member_id, name, department):

        self.__member_id = member_id
        self.__name = name
        self.__department = department
    
    def get_name(self):
        pass

    def get_department(self):
        pass


class MemberDatabaseOperations:

    def remove_member(self, member_id):
        pass

    def transfer_member(self, member_id, department):
        pass

    def save_to_database(self, member_id):
        pass

    def update_personal_details(self, member_id, personal_details):
        pass
