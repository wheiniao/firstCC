两张脸「潜空间按比例融合」工作流（ComfyUI）

为什么画布是空的？
- two_face_blend_api.json 是「API 专用」格式，只能给脚本 / 接口 POST 用。
- 在 ComfyUI 里要点「加载工作流」并看到节点，请用：two_face_blend_ui.json（带 nodes、links、version 0.4）。

文件说明
- two_face_blend_ui.json  → 浏览器打开 http://127.0.0.1:8188 ，菜单「Load」或把 json 拖进画布加载。
- two_face_blend_api.json → 仅用于 python workflows/submit_two_face_blend.py 提交队列。

用法：
1. 在 ComfyUI 里上传两张正脸/裁好的脸图到 input 目录（或界面 Load Image 里能选到的文件名）。
2. 用文本编辑器打开 two_face_blend_api.json，修改：
   - 节点 "4" inputs.image：第一张脸文件名
   - 节点 "5" inputs.image：第二张脸文件名
   - 节点 "10" inputs.blend_factor：0.0 仅脸A，1.0 仅脸B，0.5 各一半
   - 节点 "1" inputs.ckpt_name：你电脑上 models/checkpoints 里的模型名
   - 可选：节点 "11" denoise（约 0.2–0.35）越小越保留融合结构，越大越「重画」
3. 在仓库根目录执行：
   python workflows/submit_two_face_blend.py

或在 PowerShell：
   $j = Get-Content "workflows\two_face_blend_api.json" -Raw | ConvertFrom-Json
   Invoke-RestMethod -Uri "http://127.0.0.1:8188/prompt" -Method Post -Body (@{prompt=$j.prompt; client_id="firstcc"} | ConvertTo-Json -Depth 20) -ContentType "application/json"

说明：
- 两张图会先缩放到 512×512 再编码，请尽量用角度、大小接近的正脸，效果更稳。
- LatentBlend 是在 VAE 潜空间里做线性混合，再经低强度 KSampler 收接缝与肤质。
- 若只想看「纯潜空间混合」不重绘：把节点 11 的 KSampler 换成直接把节点 10 接到 VAEDecode（需自行改 JSON：12 的 samples 改为 ["10",0]，并删掉 11）。
