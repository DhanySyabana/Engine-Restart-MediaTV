FOLDERS_TO_CHECK = [
    # "BANTENTVSTREAMING",
    "BERITASATUSTREAMING",
    "CNBCSTREAMING",
    "CNNSTREAMING",
    # "DHOHOSTREAMING",
    "GARUDASTREAMING",
    "IDXSTREAMING",
    "INEWSSTREAMING",
    # "JAWAPOSSTREAMING",
    "KOMPASSTREAMING",
    "METROTVSTREAMING",
    # "NUSANTARATVSTREAMING",
    # "PONTVSTREAMING",
    "RCTISTREAMING",
    "MNCSTREAMING",
    "TRANS7STREAMING",
    "TRANSTVSTREAMING",
    "TVONESTREAMING",
    "TVRISTREAMING",
#     "TVRIBALISTREAMING",
#     "TVRIJATIMSTREAMING",
#     "TVRIKALBARSTREAMING",
#     "TVRILAMPUNGSTREAMING",
#     "TVRISULSELSTREAMING",
#     "TVRISUMUTSTREAMING",
#     "TVRIYOGYASTREAMING",
]

FOLDER_TO_CONTAINERS = {
    # "BANTENTVSTREAMING": ["engine_bantentv_v1"],
    "BERITASATUSTREAMING": ["engine_beritasatu_v1"],
    "CNBCSTREAMING": ["engine_cnbc_v1"],
    "CNNSTREAMING": ["engine_cnn_v1"],
    # "DHOHOSTREAMING": ["engine_dhoho_v1"],
    "GARUDASTREAMING": ["engine_garuda_v1"],
    "IDXSTREAMING": ["engine_idx_v1"],
    "INEWSSTREAMING": ["engine_server_converter_inews", "engine_inews_v1"],
    # "JAWAPOSSTREAMING": ["engine_jawapos_v1"],
    "KOMPASSTREAMING": ["engine_kompas_v1"],
    "METROTVSTREAMING": ["engine_metro_v1"],
    # "NUSANTARATVSTREAMING": ["engine_nusantara_v1"],
    # "PONTVSTREAMING": ["engine_pontv_v1"],
    "RCTISTREAMING": ["engine_server_converter_rcti", "engine_rcti_v1"],
    "MNCSTREAMING": ["engine_mnc_v1"],
    "TRANS7STREAMING": ["engine_trans7_v1"],
    "TRANSTVSTREAMING": ["engine_transtv_v1"],
    "TVONESTREAMING": ["engine_tvone_v1"],
    "TVRISTREAMING": ["engine_tvri_v1"],
    # "TVRIBALISTREAMING": ["engine_tvribali_v1"],
    # "TVRIJATIMSTREAMING": ["engine_tvrijatim_v1"],
    # "TVRIKALBARSTREAMING": ["engine_tvrikalbar_v1"],
    # "TVRILAMPUNGSTREAMING": ["engine_tvrilampung_v1"],
    # "TVRISULSELSTREAMING": ["engine_tvrisulsel_v1"],
    # "TVRISUMUTSTREAMING": ["engine_tvrisumut_v1"],
    # "TVRIYOGYASTREAMING ": ["engine_tvriyogya_v1"],
}

# Telegram Configuration
TELEGRAM_CONFIG = {
    "TOKEN": "8213920361:AAEMpyChKoMGb_FHw5QNVI9xdySfjP-yrtk",
    "CHAT_ID": "-1002147735635",
    "TOPIC_ID": 3042
}

# File checking parameters
CHECK_PARAMETERS = {
    "directory": "/home/kabayan/video_list",
    "time_limit": 1800,  # 30 minutes in seconds
    "min_files": 2
}
