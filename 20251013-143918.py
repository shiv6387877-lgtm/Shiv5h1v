
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black") # बैकग्राउंड काला
screen.title("Python Turtle Animation")
screen.tracer(0) # एनिमेशन को स्मूथ बनाने के लिए

# 2. कछुआ (रेप्टाइल) ऑब्जेक्ट बनाएं
player = turtle.Turtle()
player.shape("turtle") # कछुए का आकार
player.color("red")
player.speed(0) # सबसे तेज़ गति
player.penup() # ड्राइंग न करने के लिए पेन उठाएँ
