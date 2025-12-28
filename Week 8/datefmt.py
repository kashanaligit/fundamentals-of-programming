from datetime import datetime

def localize_date( timepoint, fmt ):
    if fmt == 'DMY':
        date_format = '%d.%m.%Y'
    elif fmt == 'YMD':
        date_format = '%Y.%m.%d'
    elif fmt == 'MDY':
        date_format = '%m.%d.%Y'    
    formatted_date = timepoint.strftime(date_format)
    return formatted_date