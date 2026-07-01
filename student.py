class CSStudent:

    #class variable
    stream = 'cse'

    #the init method or constructor
    def __init__ (self,roll):

        #instance variable
        self.roll = roll

    def setaddress (self, address):
        self.address = address

    #retrives instance variable
    def getaddress(self):
        return self.address

#driver code
add = CSStudent(101)
add.setaddress("pune,maharastra")
print(add.getaddress())

#object of CSStudent class
a = CSStudent(101)
b = CSStudent(102)

print(a.stream) #print "cse"
print(b.stream) #print "cse"
print(a.roll) #print 101

#class variables can be accessed using
# name also
print(CSStudent.stream) #print "cse"
