from fastapi import APIRouter
from pydantic import BaseModel

from ORM.models import Student, Course
from fastapi.exceptions import HTTPException

student_api = APIRouter()

class StudentIn(BaseModel):
    name: str
    id: int
    password: str

@student_api.get('/')
async def getallstudent():  # async很重要 如果没有的话，就不能用for循环
    students = await Student.all()# [Student(),Student()] 这是Queryset的类型,可以for循环也可以索引
# 这里的await和async都是保证异步操作的
    for stu in students:
        print(stu.name,stu.sno)

    student2 = await Student.filter(name = 'cai') # 同样的生成Queryset
    student3 = await Student.get(name = 'cai') # 返回单个Student的实例
    student4 = await Student.filter(id__gt=1) # __gt就相当于大于
    student5 = await Student.filter(id__in=[1,2,3]) #__in 和 __range不一样 in是在里面的数字，range则是范围
    student6 = await Student.all().values('name','sno') # 有N条记录就有N个字典，然后一个字典里有name和sno对应的键值对
    return "good"

@student_api.post('/')
async def addstudent(student: StudentIn):
    students = Student(name=student.name, sno=student.sno,id=student.id,pwdword=student.password)  # 这里创建了一个实例化对象
    await students.save()
    # students2 = await Student.create(name=student.name,sno=student.sno,password=student.password) 第二种方法.
# 前面是从数据库中提取数据，这里是将数据加入数据库中。
# 一对多的关系在传入的时候已经自带了，但是多对多的关系得自己加。
    choose_student = await Course.filter(id__in = student.courses)
    await students.courses.add(*choose_student)

    # 一对多查询 多对多查询
    # print(await David.clas.values('names')) 一对多查询
    # students = await Student.all().values('name','clas__name')

@student_api.put('/{student_id}')
async def updatestudent(student_id, student: StudentIn):
    data = student.model_dump()
    courses = data.pop('courses') # 去除
    await Student.filter(id=student_id).update(**data) # 直接添加会报错 因为有多对多的 得先去除

    edit_stu = await Student.get(id=student_id)
    choose_courses = await Course.filter(id__in = courses)
    await edit_stu.courses.clear()
    await edit_stu.courses.add(*choose_courses)

@student_api.delete('/{student_id}')
async def deletestudent(student_id):
    deletecount = await Student.filter(id=student_id).delete()
    if not deletecount:
        raise HTTPException(status_code=404, detail="Student not found")
    return {}


