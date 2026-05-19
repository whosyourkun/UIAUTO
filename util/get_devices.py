import subprocess

def get_devices():
    devices = subprocess.check_output(['adb', 'devices'],text=True).split()
    if len(devices) > 4:
        i = 4
        deviceList = list()
        while True:
            if i<len(devices):
                deviceList.append(devices[i])
                i+=2
            else:
                break
    else:
        print("没有设备连接")
    return deviceList

if __name__ == '__main__':
    res = get_devices()
    print(res)
