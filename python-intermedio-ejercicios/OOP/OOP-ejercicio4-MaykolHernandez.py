
class Leg:
    def __init__(self, foot):
        self.foot = foot

class Foot:
    def __init__(self):
        pass

class hand:
    def __init__(self):
        pass

class Arm:
    def __init__(self, hand):
        self.hand = hand

class Head:
    def __init__(self):
        pass

class torso:
    def __init__(self, left_arm, right_arm, left_leg, right_leg, head):
        self.left_arm = left_arm
        self.right_arm = right_arm
        self.left_leg = left_leg
        self.right_leg = right_leg
        self.head = head

right_foot = Foot()
left_foot = Foot()
right_leg = Leg(right_foot)
left_leg = Leg(left_foot)
right_hand = hand()
left_hand = hand()
right_arm = Arm(right_hand)
left_arm = Arm(left_hand)
head = Head()
torso = torso(left_arm, right_arm, left_leg, right_leg, head)

