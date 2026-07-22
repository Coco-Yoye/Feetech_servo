import xapi.api as x5
import time as t


# 关闭高级调试信息输出
x5.enable_debug_output(0)
# 控制器IP地址
ip = "192.168.2.6"
# 创建连接
handle = x5.connect(ip)
print(f"\n 控制器句柄号：{handle}")
# 获取并打印版本信息
version = x5.get_version(handle)
print(f"版本信息：{version}")
# 获取指定数字量输出端口状态
data = x5.get_do(handle, index=0)
print(f"DO0 端口状态：{data}\n")

# 系统上使能
x5.enable_servo(handle, True)
t.sleep(1)


# x5.movj(handle,point=x5.Point((726.421, 12.914, 218.47, 179.892, -28, 1.6)))
# x5.movj(handle,point=x5.Point((535.446, 0, 433.078, -180, -55.838, 0,0)))

while True:
    # ========== 运动到第一个点位 ==========
    x5.movj(handle, point=x5.Point((726.421, 12.914, 218.47, 179.892, -28, 1.6)))
    # 1. 阻塞等待运动指令执行完成
    x5.wait_move_done(handle)
    # 2. 循环校验轴到位信号，确保机械轴完全静止到位
    while True:
        sys_state = x5.get_system_state(handle)
        if sys_state.in_pos == 1:
            print("✅ 第1个点位到位，轴静止")
            break
        t.sleep(0.05)

    # ========== 运动到第二个点位 ==========
    x5.movj(handle, point=x5.Point((535.446, 0, 433.078, -180, -55.838, 0)))
    # 1. 阻塞等待运动指令执行完成
    x5.wait_move_done(handle)
    # 2. 循环校验轴到位信号
    while True:
        sys_state = x5.get_system_state(handle)
        if sys_state.in_pos == 1:
            print("✅ 第2个点位到位，轴静止")
            break
        t.sleep(0.05)

    
    x5.movj(handle, point=x5.Point((400, 0, 300, -180, -60, 0)))
    # 1. 阻塞等待运动指令执行完成
    x5.wait_move_done(handle)
    # 2. 循环校验轴到位信号
    while True:
        sys_state = x5.get_system_state(handle)
        if sys_state.in_pos == 1:
            print("✅ 第3个点位到位，轴静止")
            break
        t.sleep(0.05)


    x5.movj(handle, point=x5.Point((720.908, 13.271, -22.413, -178.895, -20.619, 0)))
    # 1. 阻塞等待运动指令执行完成
    x5.wait_move_done(handle)
    # 2. 循环校验轴到位信号
    while True:
        sys_state = x5.get_system_state(handle)
        if sys_state.in_pos == 1:
            print("✅ 第4个点位到位，轴静止")
            break
        t.sleep(0.05)

