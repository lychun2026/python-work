#18.字典 刘宇淳 2026.8.28
alien_0={'colour':'green','point':5,
        "x_position":0,"y_position":25,
        'speed':"medium"}
def x_move(alien):
    """根据速度等级进行不同快慢的x轴移动"""
    if alien['speed']=='slow':
        x_incre=1
    elif alien['speed']=='medium':
        x_incre=2
    elif alien['speed']=='fast':
        x_incre=3
    alien['x_position']+=x_incre
    return alien['x_position']
alien_0['x_position']=x_move(alien_0)
print(alien_0['x_position'])
del alien_0['colour']
print(alien_0)