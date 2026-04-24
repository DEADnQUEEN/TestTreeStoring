from typing import Optional, Union


class Node:
    def __init__(self, node_id: int, parent: Node = None, **kwargs):
        self.__id: Union[str, int] = node_id
        self.__parent: Optional[Node] = parent
        self.__parent_name = self.__parent.get_id() if self.__parent is not None else "root"
        self.__children: list[Node] = []

        self.__kwargs = kwargs


    def get_id(self) -> Union[str, int]:
        return self.__id

    def get_item(self, item_id) -> Optional[Node]:
        if self.__id == item_id:
            return self

        for child in self.__children:
            item = child.get_item(item_id)
            if item is not None:
                return item

        return None

    def to_dict(self) -> dict[str, any]:
        return {"id": self.__id, "parent": self.__parent_name, **self.__kwargs}

    def get_parent(self):
        return self.__parent

    def get_all_parents(self):
        parent = self.get_parent()
        while parent:
            yield parent
            parent = parent.get_parent()
        return

    def get_children(self):
        for child in self.__children:
            yield child
        return

    def add_child(self, child: dict[str, any]) -> bool:
        if child.get("parent") == self.get_id():
            child.pop("parent")
            self.__children.append(Node(child.pop("id"), parent=self, **child))
            return True

        for child_node in self.__children:
            if child_node.add_child(child):
                return True

        return False


class TreeStore:
    def __init__(self, store_items: list[dict[str, any]]):
        items_iter = iter(store_items)
        item = next(items_iter)
        self.__root = Node(node_id=item.get("id"), parent=None)
        for item in items_iter:
            self.__root.add_child(item)

        self.__items = store_items

    def getAll(self):
        return self.__items

    def get_item(self, item_id) -> Optional[Node]:
        return self.__root.get_item(item_id)

    def getItem(self, item_id):
        item = self.get_item(item_id)
        if item is None:
            return None
        return item.to_dict()

    def getChildren(self, child_id):
        item = self.get_item(child_id)
        if item is None:
            return None
        return [child.to_dict() for child in item.get_children()]

    def getAllParents(self, item_id):
        item = self.get_item(item_id)
        if item is None:
            return None
        return [parent.to_dict() for parent in item.get_all_parents()]


items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]

ts = TreeStore(items)
print(ts.getAll())
print(f"getItem(7)", ts.getItem(7))
print(f"getChilden(4)", ts.getChildren(4))
print(f"getChilden(5)", ts.getChildren(5))
print(f"getAllParents(7)", ts.getAllParents(7))

# Примеры использования:
#  - ts.getAll() // [
#       {"id":1,"parent":"root"},{"id":2,"parent":1,"type":"test"},{"id":3,"parent":1,"type":"test"},{"id":4,"parent":2,"type":"test"},{"id":5,"parent":2,"type":"test"},{"id":6,"parent":2,"type":"test"},{"id":7,"parent":4,"type":None},{"id":8,"parent":4,"type":None}]
#
#  - ts.getItem(7) // {"id":7,"parent":4,"type":None}
#
#  - ts.getChildren(4) // [{"id":7,"parent":4,"type":None},{"id":8,"parent":4,"type":None}]
#  - ts.getChildren(5) // []
#
#  - ts.getAllParents(7) // [{"id":4,"parent":2,"type":"test"},{"id":2,"parent":1,"type":"test"},{"id":1,"parent":"root"}]