from django.db import models
from  ckeditor_uploader.fields import  RichTextUploadingField
# Create your models here.
class Atricle(models.Model):
    title = models.CharField(max_length = 32,verbose_name="标题")
    author = models.CharField(max_length=32, verbose_name="作者")
    time = models.DateTimeField(verbose_name="时间")
    content  =RichTextUploadingField(verbose_name="内容")
    desciption = RichTextUploadingField(verbose_name="描述")
    picture = models.ImageField(upload_to="images",verbose_name="图片")

def __str__(self):
    return "文章：%s"%self.title