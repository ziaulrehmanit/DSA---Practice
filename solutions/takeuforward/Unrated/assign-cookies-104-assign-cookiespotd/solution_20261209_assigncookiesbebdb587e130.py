class Solution:
    def findMaximumCookieStudents(self, Student, Cookie):
        Student.sort()
        Cookie.sort()

        i = j = 0
        while i < len(Student) and j < len(Cookie):
            if Cookie[j] >= Student[i]:
                i += 1
                j += 1
            else:
                j += 1

        return i
