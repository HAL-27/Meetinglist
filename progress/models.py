from django.db import models
from django.contrib.auth.models import AbstractUser
from django.urls import reverse

class Account(models.Model):
  GAS_CHOICES = [
    ('pipe', '導管'),
    ('lng', 'LNG'),
    ('non', 'なし'),
  ]
  POWER_CHOICES = [
    ('high', '高圧'),
    ('ex-hight', '特別高圧'),
  ]
  id = models.PositiveIntegerField(primary_key=True)
  company = models.CharField(max_length=50, verbose_name='法人名')
  company_site = models.CharField(max_length=50, verbose_name='事業所名')
  adress = models.CharField(max_length=50, verbose_name='住所')
  gas_supply = models.CharField(max_length=10, choices=GAS_CHOICES, verbose_name='ガス供給方式')
  power_supply = models.CharField(max_length=10, choices=POWER_CHOICES, verbose_name='電力種別')

  class Meta:
    verbose_name = "顧客情報"
    verbose_name_plural = "顧客情報"

  def __str__(self):
    return self.company

class Scheme(models.Model):
  name = models.CharField(max_length=20, verbose_name='スキーム名')

  class Meta:
    verbose_name = "スキーム"
    verbose_name_plural = "スキーム"

  def __str__(self):
    return self.name

class Team(models.Model):
  name = models.CharField(max_length=20, verbose_name='チーム名')

  class Meta:
    verbose_name = "チーム"
    verbose_name_plural = "チーム"

  def __str__(self):
    return self.name

class Staff(AbstractUser):
  POSITION_CHOICES = [
        ('staff', '担当'),
        ('tl', 'TL'),
        ('gm', 'GM'),
  ]
  team = models.ForeignKey(Team, null=True, on_delete=models.DO_NOTHING, verbose_name='チーム')
  name_jp = models.CharField(max_length=10, verbose_name='表示名')
  position = models.CharField(max_length=5, choices=POSITION_CHOICES, verbose_name='役職')

  class Meta:
    verbose_name = "担当"
    verbose_name_plural = "担当"

  def __str__(self):
    return f"{self.name_jp}({self.username})"

class Status(models.Model):
  OPTION_CHOICES = [
        (1, '引き合い'),
        (2, '仮契約'),
        (3, '契約'),
  ]
  stat = models.PositiveIntegerField(choices=OPTION_CHOICES, verbose_name='ステータス名')
  up_date = models.DateField(verbose_name='更新日')
  staff = models.ForeignKey(Staff, on_delete=models.DO_NOTHING, verbose_name='担当者')

  class Meta:
    verbose_name = "ステータス"
    verbose_name_plural = "ステータス"

  def __str__(self):
    return f"{self.stat}"

class Project(models.Model):
  RANK_CHOICES = [
    ('s', 'S'),
    ('a', 'A'),
    ('b', 'B'),
    ('c', 'C'),
    ('d', 'D'),
    ('ng', '失注')
  ]
  id = models.AutoField(primary_key=True)
  name = models.CharField(max_length=50, verbose_name='案件名')
  scheme = models.ForeignKey(Scheme, on_delete=models.DO_NOTHING, verbose_name='スキーム')
  machine = models.CharField(max_length=100, verbose_name='機種')
  capacity = models.PositiveIntegerField(verbose_name='容量')
  subsidy = models.CharField(max_length=100, verbose_name='補助金')
  front = models.CharField(max_length=10, verbose_name='拠点/営業所')
  front_staff = models.CharField(max_length=10, verbose_name='拠点担当')
  staff = models.ManyToManyField(Staff, verbose_name='担当者')
  rank = models.CharField(max_length=5, choices=RANK_CHOICES, verbose_name='成約ランク')
  profit = models.PositiveIntegerField(verbose_name='見込み利益')
  start_date = models.DateField(verbose_name='稼働開始予定')
  account = models.ForeignKey(Account, on_delete=models.CASCADE, verbose_name='顧客情報')
  status = models.ForeignKey(Status, on_delete=models.DO_NOTHING, verbose_name='ステータス')

  class Meta:
    verbose_name = "案件情報"
    verbose_name_plural = "案件情報"

  def __str__(self):
    return self.name
  
  def get_absolute_url(self):
    return reverse('project_list')

class GasCompany(models.Model):
  account = models.ForeignKey(Account, on_delete=models.CASCADE, verbose_name='顧客情報', null=True)
  name = models.CharField(max_length=20, verbose_name='ガス会社名')

  class Meta:
    verbose_name = "ガス会社"
    verbose_name_plural = "ガス会社"

  def __str__(self):
    return self.name

class PowerCompany(models.Model):
  accout = models.ForeignKey(Account, on_delete=models.CASCADE, verbose_name='顧客情報', null=True)
  name = models.CharField(max_length=20, verbose_name='電力会社名')

  class Meta:
    verbose_name = "電力会社"
    verbose_name_plural = "電力会社"

  def __str__(self):
    return self.name

class Progress(models.Model):
  CATEGORY_CHOICES = [
    ('proposal', '提案中'),
    ('prov_contract', '仮契約中'),
    ('contract', '合意中'),
    ('service', 'サービス開始'),
    ('trouble', 'トラブル対応')
  ]
  project = models.ForeignKey(Project, on_delete=models.CASCADE, verbose_name='案件情報')
  up_date = models.DateField(verbose_name='更新日')
  memo = models.TextField(verbose_name='進捗内容')
  category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='分類')
  staff = models.ForeignKey(Staff, on_delete=models.PROTECT, verbose_name='担当者情報')

  class Meta:
    verbose_name = "進捗情報"
    verbose_name_plural = "進捗情報"

  def __str__(self):
    return self.project.name
  
  def get_absolute_url(self):
    return reverse('progress_list')


