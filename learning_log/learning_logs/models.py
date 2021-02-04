from django.db import models

# Create your models here.

class Topic(models.Model):
    text = models.CharField(max_length=120)
    data_added = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return  self.text

class Entry(models.Model):
    topic = models.ForeignKey(Topic,on_delete=models.CASCADE) #引用数据库中的另一条记录
    text = models.TextField() #不限制长度
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta: #存储管理模块的额外信息
        verbose_name_plural = 'entries'
    def __str__(self):
        return self.text[:50] + "..." #只返回test 前50个字符
