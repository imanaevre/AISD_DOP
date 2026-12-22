class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Codec:
    def serialize(self, root):
        tokens = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                stack.extend((node.right, node.left))
        return ",".join(tokens)

    def deserialize(self, data):
        dummy = TreeNode()
        # Стек свободных мест вместо рекурсии для глубоких деревьев.
        slots = [(dummy, "left")]
        for token in data.split(","):
            parent, side = slots.pop()
            if token != "#":
                node = TreeNode(int(token))
                setattr(parent, side, node)
                slots.extend(((node, "right"), (node, "left")))
        if slots:
            raise ValueError("Неполное дерево")
        return dummy.left
