import streamlit as st

st.set_page_config(page_title='小狗之家',page_icon='🐶')

images = [
    {
        'url':'https://retractionwatch.com/wp-content/uploads/2021/12/Cute_dog.jpeg',
        'parm':'棕色狗'
    },
    {
        'url':'https://anzen-dogfood.com/wp-content/uploads/2019/02/dog-3635504_960_720-1.jpg',
        'parm':'白毛狗' 
    },
    {
        'url': 'https://wallpapercat.com/w/full/4/2/c/24310-2560x2048-desktop-hd-dog-wallpaper-image.jpg',
        'parm':'玫瑰小金毛'
    },
    {
        'url':  'https://merriam-webster.com/assets/mw/images/gallery/gal-wap-slideshow-slide/image1759387731-5484-ccc1aa0786a44d8da7f5189fe718b809@2x.jpg',
        'parm':'大金毛'
    },
    {
        'url': 'https://img2.chinadaily.com.cn/images/202006/22/5ef0277da3108348fcd74e47.jpeg',
        'parm':'跑起来的小狗'
    }
]

#将ind的值存储到streamlit的内存中,如果内存中没有ind，才要设置成0
if 'ind' not in st.session_state:
    st.session_state['ind']= 0

# defino:定义
def nextLmg (): 
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
def nextImg (): 
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)

# st.imageO总共两个参数，url:图片地址 caption:图片的备注
st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])

c1, c2 = st.columns(2)

#st.buttonO按钮，text:按钮的文字，on_click:点击按钮之后要做的事情
with c1:
    st.button('上一张',on_click=nextLmg,use_container_width=True)

with c2:
    st.button('下一张',on_click=nextImg,use_container_width=True)


