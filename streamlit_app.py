import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="게임별 맞춤 컴퓨터 사양 가이드",
    page_icon="🎮",
    layout="centered"
)

# 게임 사양 데이터 정의
game_specs = {
    "리그 오브 레전드 (League of Legends)": {
        "genre": "MOBA / AOS",
        "min": {
            "CPU": "Intel Core i3-530 / AMD A6-3650",
            "RAM": "2 GB",
            "GPU": "NVIDIA GeForce 9600GT / AMD HD 6570 / Intel HD 4600",
            "Storage": "16 GB HDD 이상",
            "OS": "Windows 10 (64-bit)"
        },
        "rec": {
            "CPU": "Intel Core i5-3300 / AMD Ryzen 3 1200",
            "RAM": "4 GB",
            "GPU": "NVIDIA GeForce GTX 560 / AMD Radeon HD 6950 / Intel UHD 630",
            "Storage": "16 GB SSD 권장",
            "OS": "Windows 10 / 11 (64-bit)"
        }
    },
    "발로란트 (Valorant)": {
        "genre": "FPS / 전술 슈팅",
        "min": {
            "CPU": "Intel Core 2 Duo E8400 / AMD Athlon 200GE",
            "RAM": "4 GB",
            "GPU": "Intel HD 4000 / AMD Radeon R5 200",
            "Storage": "30 GB 이상",
            "OS": "Windows 10 (Build 19041+) 64-bit"
        },
        "rec": {
            "CPU": "Intel i3-4150 / AMD Ryzen 3 1200",
            "RAM": "4 GB",
            "GPU": "NVIDIA GeForce GT 730 / AMD Radeon R7 240",
            "Storage": "30 GB SSD 권장",
            "OS": "Windows 10 / 11 (64-bit)"
        }
    },
    "배틀그라운드 (PUBG)": {
        "genre": "배틀로얄 FPS",
        "min": {
            "CPU": "Intel Core i5-4430 / AMD FX-6300",
            "RAM": "8 GB",
            "GPU": "NVIDIA GeForce GTX 960 2GB / AMD Radeon R7 370 2GB",
            "Storage": "40 GB 이상",
            "OS": "Windows 10 (64-bit)"
        },
        "rec": {
            "CPU": "Intel Core i5-6600K / AMD Ryzen 5 1600",
            "RAM": "16 GB",
            "GPU": "NVIDIA GeForce GTX 1060 3GB / AMD Radeon RX 580 4GB",
            "Storage": "40 GB SSD 권장",
            "OS": "Windows 10 / 11 (64-bit)"
        }
    },
    "오버워치 2 (Overwatch 2)": {
        "genre": "팀 기반 슈팅",
        "min": {
            "CPU": "Intel Core i3 / AMD Phenom X3 8650",
            "RAM": "6 GB",
            "GPU": "NVIDIA GeForce GTX 600 series / AMD Radeon HD 7000 series",
            "Storage": "50 GB 이상",
            "OS": "Windows 10 (64-bit)"
        },
        "rec": {
            "CPU": "Intel Core i7 / AMD Ryzen 5",
            "RAM": "8 GB",
            "GPU": "NVIDIA GeForce GTX 1060 / AMD Radeon RX 6400",
            "Storage": "50 GB SSD 권장",
            "OS": "Windows 10 / 11 (64-bit)"
        }
    },
    "사이버펑크 2077 (Cyberpunk 2077)": {
        "genre": "오픈월드 액션 RPG (고사양)",
        "min": {
            "CPU": "Intel Core i7-6700 / AMD Ryzen 5 1600",
            "RAM": "12 GB",
            "GPU": "NVIDIA GeForce GTX 1060 6GB / AMD Radeon RX 580 8GB",
            "Storage": "70 GB SSD 필수",
            "OS": "Windows 10 (64-bit)"
        },
        "rec": {
            "CPU": "Intel Core i7-12700 / AMD Ryzen 7 7800X3D",
            "RAM": "16 GB",
            "GPU": "NVIDIA GeForce RTX 2060 SUPER / AMD Radeon RX 5700 XT",
            "Storage": "70 GB SSD 필수",
            "OS": "Windows 10 / 11 (64-bit)"
        }
    }
}

# UI 타이틀
st.title("🎮 게임별 맞춤 컴퓨터 사양 가이드")
st.write("원하는 게임을 선택하시면 플레이에 필요한 컴퓨터 사양을 바로 확인하실 수 있습니다.")

st.markdown("---")

# 게임 선택 사이드바 또는 메인 드롭다운
selected_game = st.selectbox(
    "조회할 게임을 선택하세요👇",
    list(game_specs.keys())
)

# 선택된 게임의 사양 가져오기
spec_info = game_specs[selected_game]

# 게임 정보 출력
st.subheader(f"🔍 {selected_game}")
st.caption(f"장르/특징: {spec_info['genre']}")

# 최소 사양 / 권장 사양 탭 구성
tab1, tab2 = st.tabs(["📉 최소 사양", "📈 권장 사양"])

with tab1:
    st.markdown("### ⚠️ 게임 실행을 위한 최소한의 조건")
    min_spec = spec_info["min"]
    
    # 표(Table) 형태로 깔끔하게 출력
    st.table({
        "부품 종류": list(min_spec.keys()),
        "상세 사양": list(min_spec.values())
    })

with tab2:
    st.markdown("### ✨ 원활한 플레이를 위한 추천 조건")
    rec_spec = spec_info["rec"]
    
    st.table({
        "부품 종류": list(rec_spec.keys()),
        "상세 사양": list(rec_spec.values())
    })

st.markdown("---")
st.info("💡 **팁:** 쾌적한 게이밍 환경과 프레임 유지를 위해 가급적 **권장 사양 이상**의 하드웨어를 사용하는 것을 권장하며, 게임은 **SSD**에 설치하는 것이 로딩 속도 향상에 큰 도움이 됩니다.")