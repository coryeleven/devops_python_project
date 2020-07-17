"""一个可用于表示汽车的car"""
class Car():
    def __init__(self,manufacturer, model, year):
        #初始化汽车属性
        self.manufacturer = manufacturer
        self.model = model
        self.year =year
        #添加一个历程的属性，默认值为0
        self.odometer_reading = 0
    def get_descriptive_name(self):
        """返回汽车的描述信息"""
        long_name = str(self.year) + " " + self.manufacturer + " " + self.model
        return  long_name.title()
    def read_odometer(self):
        """打印汽车的里程"""
        print("This car has " + str(self.odometer_reading) + " miles on it.")
    def update_odometer(self,mileage):
        """可以修改里程表"""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")
    def increment_odometer(self, miles):
        """将里程表读数增加指定的量。"""
        self.odometer_reading += miles


class Battery():
    """一次模拟电动汽车电瓶的简单测试"""
    def __init__(self,battery_size=85):
        self.battery_size = battery_size

    def describe_battery(self):
        """打印一条描述电瓶容量的消息。"""
        print("This car has a " + str(self.battery_size) + "-kWh battery.")

    def get_range(self):
        """打印一条消息，指出电瓶的续航里程。"""
        if self.battery_size == 60:
            range = 140
        elif self.battery_size == 85:
            range = 185
            message = "This car can go approximately " + str(range)
            message += " miles on a full charge."
            print(message)

    def upgrade_battery(self):
            """在可能的情况下将电瓶升级。"""
            if self.battery_size == 60:
                self.battery_size = 85
                print("Upgraded the battery to 85 kWh.")
            else:
                print("The battery is already upgraded.")
class ElectricCar(Car):
    def __init__(self,manufacturer, model, year):
        """
               初始化父类的属性，再初始化电动汽车特有的属性。
               """
        super().__init__(manufacturer, model, year)
        self.battery = Battery()