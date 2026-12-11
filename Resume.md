@import "resume-dark.css"
<div style="display:flex; align-items:center; justify-content:center; gap:24px;">
    <span style="display:block; width:104px; flex:none;"></span>
    <div style="flex:1; text-align:center; min-width:0;">
        <h1 style="border-bottom:none !important; margin:0;">谭宏劼</h1>
        <div>
            <span>
                <img src="assets/phone-solid.svg" width="18">
                18062711141
            </span>
            ·
            <span>
                <img src="assets/envelope-solid.svg" width="18">
                hongjietan@outlook.com
            </span>
            ·
            <span>
                <img src="assets/github-brands.svg" width="18">
                <a href="https://github.com/hjtan9809">Hj.Tan</a>
            </span>
        </div>
    </div>
    <img src="assets/avatar.jpg" width="104" alt="证件照" style="flex:none; border:1px solid #e3e3e3; border-radius:2px;">
</div>

<div style="border-bottom:1px solid #eee; margin:0 0 4px;"></div>

 ## <img src="assets/info-circle-solid.svg" width="30"> 个人信息

- 男,28
- 求职意向:嵌入式软件工程师 / 边端AI算法工程师
- 核心方向:STM32 MCU/MPU嵌入式开发,小模型结构设计与量化压缩,端侧推理部署与性能调优
- 个人优势:一年以上正式嵌入式开发经验(另有9个月实习)+ 硕士边端AI课题,软硬件贯通;既能写驱动,调外设与内存布局,也能从网络结构与量化策略上把模型压进MCU的Flash/RAM预算。

## <img src="assets/graduation-cap-solid.svg" width="30"> 教育经历

- 硕士,熊本大学,信息电气专业,2023.03~2026.03
  - 研究课题:基于STM32的皮肤病识别边端小模型优化与部署
- 学士,武汉工商学院,物联网工程专业,2017.09~2021.07
- 英语TOEIC 685,阅读文档与论文
- 日语N2,工作及日常交流,发表演讲

## <img src="assets/briefcase-solid.svg" width="30"> 工作经历

- **武汉中智讯有限公司 | 智联网教具研发组 | 嵌入式软件工程师 | 2021.09~2022.10**
  - 智联网教具系列产品

- **重庆瑞普机器人研究院 | 嵌入式软件实习生 | 2020.07~2021.04**
  - 机器人下位机

## <img src="assets/project-diagram-solid.svg" width="30"> 项目经历

- **边端AI皮肤病识别：小模型设计 + MCU部署 | 硕士课题 | TensorFlow + STM32H743**
  - 技术栈:MobileNetV3,MLP瓶颈块,结构裁剪,PTQ int8量化,X-CUBE-AI;DCMI/FMC/SDRAM,MPU与D-Cache,STM32IPL。
  - <a href="https://github.com/hjtan9809/Optimization-of-Deep-Learning-Models-for-Microcontrollers">小模型设计与对比实验</a><img src="assets/github-brands.svg" width="18">:在ST Model Zoo图像分类流水线上搭建,训练→量化→评估→基准测试的配置化闭环(Hydra+MLflow);以MobileNetV3为骨架,用MLP瓶颈块(MLP_bneck)替换网络浅层倒残差,并精简冗余结构,得到39类分类模型。
  - 在同等量化条件与同一测试集下与MobileNetV2/V3,fdMobileNet,EfficientNetV2对比:精度85.54%(MobileNetV3-0.5为85.17%),ROM 262 KB(较MobileNetV3-0.5的627 KB降低58%),MACs 19.1 M,运行时RAM 153 KB(较MobileNetV2-0.25的607 KB降低75%),单帧推理约168 ms(较MobileNetV2-0.25快37%)。
  - <a href="https://github.com/hjtan9809/STM32h743_AI">嵌入式部署</a><img src="assets/github-brands.svg" width="18">:OV5640→DCMI+DMA→224×224 RGB565帧→STM32IPL格式转换直接写入网络输入张量→int8 CNN(权重671 KB,激活153 KB,20.2 MMAC,经X-CUBE-AI 8.1.0生成)→800×480 FMC屏实时显示分类结果;通过链接脚本把激活缓冲固定到SDRAM,配置7段MPU与缓存属性,避免逐帧拷贝与Cache一致性问题。
  - 模型侧与固件侧分仓维护,固件内已内置一份671 KB基线模型,替换为上述262 KB小模型只需重生成X-CUBE-AI代码与标签表,预处理与后处理均无需改动。

- **智联网教具系列产品 | STM32 + FreeRTOS + ESP32**
  - 技术栈:emWin,MQTT,FatFS,ESP32 Wi-Fi/BLE,OV5640摄像头,电机驱动,指纹,非侵入式血氧监测等外设。
  - 完成系列产品uCOS至FreeRTOS系统迁移,指纹模块等驱动替换,以及摄像头+LCD类产品内存使用与分配逻辑重构,峰值RAM占用降低40%,解决RAM占用溢出的问题。
  - 输出全套产品运维文档，支撑教学团队使用，降低后续维护成本。

- **机器人下位机 | STM32 + 运动控制**
  - 技术栈:SPI,I2C,CANopen,RJ45-串口;碰撞条,无线遥控红外接收器,电机控制器等外设。
  - 实现四轮巡检机器人,两轮AGV运动控制;完成碰撞检测逻辑开发,触发紧急制动保护整机安全,样机完成现场调试验证。

- **个人开源与 Linux 桌面项目 | Shell + Lua + QML**
  - 技术栈:grep/sed/awk/Shell,systemd,polkit,niri(wayland),Quickshell/QML,Lua/Luau,Python。
  - Linux运维:长期维护一台Debian NAS,作为软路由,数据存储与私人服务节点。
  - <a href="https://github.com/hjtan9809/linux_init_shell">Linux桌面配置脚本</a><img src="assets/github-brands.svg" width="18">:以openSUSE Tumbleweed最小化安装为起点,两个Shell脚本一键装出完整niri+Noctalia桌面;含btrfs挂载优化,firewalld/ClamAV/Cockpit加固,greetd登录,中文字体与fcitx5及NVIDIA分支配置;解析`niri msg outputs`自动推导缩放比,同步写入niri配置,Xft.dpi,kmscon字号。
  - <a href="https://github.com/hjtan9809/TaskbarLyrics">任务栏歌词插件</a><img src="assets/github-brands.svg" width="18">:基于Quickshell的QML插件,通过MPRIS读取播放状态,再向本机LX Music接口(23330端口)拉取逐行歌词并做时间轴对齐,含请求防抖,切换歌曲时取消在途请求,状态机与设置面板。
  - <a href="https://github.com/hjtan9809/zypper-updater">系统更新插件</a><img src="assets/github-brands.svg" width="18">:Noctalia的Luau插件,含任务栏组件,弹出面板与后台服务;以非特权方式读取zypper缓存检查更新,更新动作经polkit规则与特权helper提权执行,区分`dup`与跳过个别包时的`update`策略,支持Flatpak与重启提示,并做了多语言。
  - <a href="https://github.com/hjtan9809/localsend">LocalSend插件(修复)</a><img src="assets/github-brands.svg" width="18">:fork上游Noctalia插件,定位并修复文件选择窗口打开数秒后自动退出的问题。

## <img src="assets/tools-solid.svg" width="30"> 技能清单

- 嵌入式C/C++:STM32,FreeRTOS,uCOS,HAL/LL,SPI/I2C/CAN/USB,FatFS,emWin,MQTT,DCMI/LTDC/FMC/SDRAM,摄像头与显示屏驱动
- 端侧AI:TensorFlow/Keras,TFLite,PTQ int8量化与结构裁剪,X-CUBE-AI,CMSIS-NN,模型Flash/RAM/时延基准测试与调优
- 工程与工具:Hydra,MLflow,Python,Git,Linux(Bash/systemd/polkit),Wayland(niri),Quickshell/QML,Lua/Luau
- 有经验:STM32MPU,OpenSTLinux/OpenSTDROID