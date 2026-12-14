import gradio as gr

# 功能一的核心邏輯 (對應第一個 Gradio 網站)
def function_one_logic(input_text):
    # TODO: 請在此處實作第一個功能的核心邏輯
    return f"功能一處理結果: {input_text}"

# 功能二的核心邏輯 (對應第二個 Gradio 網站)
def function_two_logic(input_image):
    # TODO: 請在此處實作第二個功能的核心邏輯
    return f"功能二已接收輸入"

# 使用 Gradio Tab 建立分頁，完美合併兩個網站的功能
with gr.Blocks(title="合併版多功能應用程式") as demo:
    gr.Markdown("# 歡迎使用整合型應用服務")
    
    with gr.Tab("功能分頁一"):
        gr.Markdown("### 這是原第一個網站的功能")
        text_input = gr.Textbox(label="請輸入文字")
        text_output = gr.Textbox(label="輸出結果")
        btn1 = gr.Button("開始執行")
        btn1.click(fn=function_one_logic, inputs=text_input, outputs=text_output)
        
    with gr.Tab("功能分頁二"):
        gr.Markdown("### 這是原第二個網站的功能")
        image_input = gr.Image(label="請上傳圖片")
        image_output = gr.Textbox(label="處理狀態")
        btn2 = gr.Button("上傳並處理")
        btn2.click(fn=function_two_logic, inputs=image_input, outputs=image_output)

if __name__ == "__main__":
    # 本地測試時啟動，並允許建立分享連結
    demo.launch(share=True)
