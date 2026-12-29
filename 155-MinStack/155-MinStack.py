# Last updated: 12/29/2026, 2:26:21 PM
class MinStack(object):

    def __init__(self):
        self.data_stack = []
        self.min_stack = []
        

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        self.data_stack.append(value)
        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)
        

    def pop(self):
        """
        :rtype: None
        """
        # self.data_stack.pop()
        if self.data_stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()
        

    def top(self):
        """
        :rtype: int
        """
        return self.data_stack[-1]

    def getMin(self):
        """
        :rtype: int
        """
        return self.min_stack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()