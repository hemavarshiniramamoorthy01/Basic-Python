# classb_py.py

class Multiple:
    fields = ["Machine learning", "Neural Networks", "Vision", "Robotics", "Speech Processing", "Natural Language Processing"]

    def Subfields(self):
        print("Sub-fields in AI are:")
        for field in self.fields:
            print(field)

    def OddEven(self, num):
        if num % 2 == 0:
            print(num, "is even number")
        else:
            print(num, "is odd number")

    def Eligible(self, gender, age):
        if gender.lower() == "male" and age >= 21:
            print("Eligible")
        elif gender.lower() == "female" and age >= 18:
            print("Eligible")
        else:
            print("Not Eligible")

    def percentage(self, tot):
        print("Total:", tot)
        print("Percentage:", tot / 5)

    def area_of_triangle(self, height, breadth):
        print("Height:", height)
        print("Breadth:", breadth)
        print("Area formula: (Height * Breadth) / 2")
        area = (height * breadth) / 2
        print("Area of Triangle:", area)

    def perimeter_of_triangle(self, height1, height2, breadth):
        print("Height1:", height1)
        print("Height2:", height2)
        print("Breadth:", breadth)
        print("Perimeter formula: Height1 + Height2 + Breadth")
        perimeter = height1 + height2 + breadth
        print("Perimeter of Triangle:", perimeter)
