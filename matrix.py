class Matrix:
    def __init__(self,rows : int,columns :int):
        self.rows = rows
        self.columns = columns
        self.Matrice = [[0 for _ in range(columns)] for _ in range(rows)]
        # for i in range(rows):
        #     for j in range(columns):
        #         self.Matrice[i][j] = input()
    def GetMatrix(self):
        for i in range(self.rows):
            for j in range(self.columns):
                self.Matrice[i][j] = int(input())

    def Print(self):
        for i in range(self.rows):
            for j in range(self.columns):
                print(self.Matrice[i][j],end=" ")
            print()
    def __add__(self,other):
        if(isinstance(self,Matrix) and isinstance(other,Matrix)):
            if((self.rows == other.rows) and (self.columns==other.columns)):
                ans = Matrix(self.rows,self.columns)
                for i in range(self.rows):
                    for j in range(self.columns):
                        ans.Matrice[i][j] = self.Matrice[i][j] + other.Matrice[i][j]
            # return ans 
            else:
                raise TypeError
            return ans
        else:
            raise TypeError("Invalid Operand for +")
    def __sub__ (self,other):
            if(isinstance(self,Matrix) and isinstance(other,Matrix)):
                if((self.rows == other.rows) and (self.columns==other.columns)):
                    ans = Matrix(self.rows,self.columns)
                    for i in range(self.rows):
                        for j in range(self.columns):
                            ans.Matrice[i][j] = self.Matrice[i][j] - other.Matrice[i][j]
                # return ans 
                else:
                    raise TypeError
                return ans
            else:
                raise TypeError("Invalid Operand For -")
    
    def __mul__(self, other):

    # Matrix x Matrix
        if isinstance(other, Matrix):
            if self.columns != other.rows:
                raise TypeError("Invalid matrix dimensions")

            ans = Matrix(self.rows, other.columns)

            for i in range(self.rows):
                for j in range(other.columns):
                    for k in range(self.columns):
                        ans.Matrice[i][j] += (
                            self.Matrice[i][k] * other.Matrice[k][j]
                        )

            return ans
        # Matrix x number 
        elif isinstance(other, (int, float)):
            ans = Matrix(self.rows, self.columns)
            for i in range(self.rows):
                for j in range(self.columns):
                    ans.Matrice[i][j] = self.Matrice[i][j] * other

            return ans
        else:
            raise TypeError("Unsupported operand for *")
    def __eq__(self,other):
        if(isinstance(self,Matrix) and isinstance(other,Matrix)):
            if(self.rows == other.rows and self.columns == other.columns):
                for i in range(self.rows):
                    for j in range(self.columns):
                        if(self.Matrice[i][j] == other.Matrice[i][j]):
                            continue
                        else:
                            return False
                return True
            else:
                return False
        else:
            raise TypeError("Invalid Operand for ==")
    def det(self):
        if(self.rows == self.columns):
            n = self.rows
            if ( n == 1):
                return self.Matrice[0][0]
            if(n ==2 ):
                return ((self.Matrice[0][0]*self.Matrice[1][1]) - (self.Matrice[0][1]*self.Matrice[1][0]) )

            # for larger n matrix
            dete = 0
            for j in range(n):
                minor = Matrix(n-1,n-1)
                for i in range(1,n):
                    index = 0
                    for k in range(n):
                        if k==j:
                            continue
                        minor.Matrice[i-1][index] = self.Matrice[i][k]
                        index +=1
                dete += ( ((-1)**j) * self.Matrice[0][j] * minor.det())
            return dete
        else:
            raise TypeError("Invalid Matrix")
    def Trace(self):
        if(self.rows == self.columns):
            m = 0
            for i in range(self.rows):
                m += self.Matrice[i][i]
            return m
        else:
            raise TypeError("Cant Find Trace")
    def rank(self):
        if self.rows == 1:
            return 1 if self.Matrice[0][0] != 0 else 0
        if(self.rows==self.columns):
            # has_a_zero_det_minor = 0
            # rank = self.rows
            n = self.rows
            if(not self.det()):
                max_rank = 0
                # rank -= 1
                for j in range(n):
                    minor = Matrix(n-1,n-1)
                    for i in range(1,n):
                        index = 0
                        for k in range(n):
                            if k==j:
                                continue
                            minor.Matrice[i-1][index] = self.Matrice[i][k]
                            index +=1
                    if(minor.det()):
                        # has_a_zero_det_minor = 1
                        return n-1
                    else:
                        #recursive call to this function with minor
                        max_rank = max(max_rank,minor.rank())
                return max_rank
            else:
                return n
M = Matrix(3,3)
# N = Matrix(2,3)
M.GetMatrix()
M.Print()
print()
print(M.rank())
print(M.det())
# print()
# L = M-N
# L.Print()