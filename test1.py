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

# ========== 设置全局运动速度 ==========
x5.set_speed(handle, 15)
# 读取验证速度是否设置成功
cur_speed = x5.get_speed(handle)
print(f"全局速度已设置为：{cur_speed}%\n")

# 预定义4个目标点位（x,y,z,a,b,c）
target_list = [
    (726.421, 12.914, 218.47, 179.892, -28, 1.6),
    (535.446, 0, 433.078, -180, -55.838, 0),
    (400, 0, 300, -180, -60, 0),
    (720.908, 13.271, -22.413, -178.895, -20.619, 0)
]

while True:
    for idx, target in enumerate(target_list, 1):
        tx, ty, tz, ta, tb, tc = target
        # 下发运动指令
        x5.movj(handle, point=x5.Point((tx, ty, tz, ta, tb, tc, 0, 0, 0)))
        # 等待运动指令执行完成
        x5.wait_move_done(handle)

        # 纯状态判断：无固定延时，到位且误差<0.1mm才通过
        while True:
            sys_state = x5.get_system_state(handle)
            cur_pose = x5.get_cpoint(handle)
            # 计算三维空间位置误差（欧氏距离）
            pos_error = (
                (tx - cur_pose.pose.x) ** 2 +
                (ty - cur_pose.pose.y) ** 2 +
                (tz - cur_pose.pose.z) ** 2
            ) ** 0.5

            # 双重条件：轴静止到位 + 位置误差小于0.1mm
            if sys_state.in_pos == 1 and pos_error < 0.1:
                print("=" * 50)
                print(f"  第{idx}个点位到位")
                print(f"  到位信号：{sys_state.in_pos}")
                print(f"  位置误差：{pos_error:.4f} mm")
                print(f"  当前TCP：X={cur_pose.pose.x:.3f}  Y={cur_pose.pose.y:.3f}  Z={cur_pose.pose.z:.3f}")
                break

    print("\n一轮循环完成，开始下一轮\n")
