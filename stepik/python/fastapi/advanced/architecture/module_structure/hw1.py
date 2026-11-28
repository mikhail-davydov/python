class CategoryCRUD:
    def __init__(self):
        self.items = []

    def create(self, name):
        category = {"id": len(self.items) + 1, "name": name}
        self.items.append(category)
        return category

    def get_all(self):
        return self.items
