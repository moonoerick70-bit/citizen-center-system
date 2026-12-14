class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []

class ServiceTree:
    def __init__(self):
        self.root = TreeNode("Citizen Services")
        registration = TreeNode("Registration")
        permits = TreeNode("Permits")
        business = TreeNode("Business Services")
        registration.children = [TreeNode("National Registration"), TreeNode("Birth Certificates")]
        permits.children = [TreeNode("Trading Permit"), TreeNode("Building Permit")]
        business.children = [TreeNode("Business Registration"), TreeNode("Tax Services")]
        self.root.children = [registration, permits, business]

    def preorder(self, node=None):
        node = self.root if node is None else node
        result = [node.name]
        for child in node.children:
            result.extend(self.preorder(child))
        return result

    def postorder(self, node=None):
        node = self.root if node is None else node
        result = []
        for child in node.children:
            result.extend(self.postorder(child))
        result.append(node.name)
        return result

    def display(self, node=None, level=0):
        node = self.root if node is None else node
        lines = ["  " * level + "- " + node.name]
        for child in node.children:
            lines.extend(self.display(child, level + 1))
        return lines
