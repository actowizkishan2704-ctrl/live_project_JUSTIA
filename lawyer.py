import requests
from curl_cffi import requests
from lxml import html 
from db import JustiaDB
from rich import print
cookies = {
    'referrer': 'https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg',
    'cornell_lead': 'false',
    'SESSJUSTIA': '17mc41foh2ls48lifuohqjo500',
    'j_cookie_profiles_saved': '{}',
    'j_cookie_profiles_compare': '{}',
    'marketing_sess': 'eyJpdiI6Ikl2UWdnbU1PXC9BYXhhamZER1h5Mm9nPT0iLCJ2YWx1ZSI6IlI2WVFlMGQ3MkRRZ2Yyd2N0M3ZuSjVmZ1N1cW80TCt5b2tzVlg1Y3FYVENZTGhqZUV2YWFQWVhHYlZnUjFpdUwiLCJtYWMiOiIxYTJmMjU2MzQ3ODA0NzExYTcxNWUzNGE5ZDNkNDhiYzNiNjlhZjE5MzY0MTI5MGJmNmI1YTA3MTk1MTI3N2IyIn0%3D',
    'j_cookie_profiles_rv': '%7B%221006324%22%3A1782366389973%2C%221497164%22%3A1782362524440%2C%221823280%22%3A1782304735707%2C%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D',
    'jtime': '1782367409',
    'jlisting_location': 'a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2245.23401950%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-68.97571400%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22ME%22%3Bs%3A9%3A%22statefull%22%3Bs%3A5%3A%22Maine%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2220%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A5%3A%22Maine%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A5%3A%22maine%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D',
    'cf_clearance': 'Moum7hgQK7JqMJybyS0Zz6LZRkDV.RmcnBvh7Tw4Vvo-1782375859-1.2.1.1-_Z7.26185PXkf2jbjDu3bkWb3CxgcadYvfLZI9YcT7L2Zks5QdBbL.00BzDGf6y8Yd8lmir9Azka90sCaoCVMoYLBjluGbWEbSuSVVxh08Lr0.sZHijHBnB2EBUvz1Dipr_Co_54OMRrtS3w9jBHnz09STzgFi.WC7i9r.RxMw8mvpZSFLw8U.ZhZrx2HxvcQkjJ2S3B5lAXkPZ7EAwLwR6eGGXiwN02B5VgkRMn83DDjlMBPyxwDCtMdN1msSUMvWEoBTCG.vH5Q80mnyHBjhFi1FU7G8X2cIfQQAxNwcJrjX.jW9YIDr6jEtj80yxydY_gdd77WGUDy.ftUqOVRKmEFoPOv5fP5AioJtczoaKuJ_WMF9nlPq1rRXkbk2ms.RSKKSC22jVjvKKNQMUQ8u0.3hln.2WNUvVfGfSMfGtC5zLaUsPxjbOhaOomZXuZ',
    '__cf_bm': 'AiD71jgoOBHC_4lY.Xpc1rQENEqYkz8g1tMtAG8rRps-1782375859.4364934-1.0.1.1-DbX7l8hAhI7H39BEv72WCDPajms5nXU856UEsytYkko4sPhhxVvywaDloT881kasfTNPHuOnxUmEKx7sggHkarDphpL4XScga9gtRNMMLmqcyarM4Tk0OMbxUSqGOA7W',
    'jll_history': '%7B%22ts%22%3A1782375858%2C%22cnt%22%3A2%7D',
    'f-jtime': '133',
    'search_assistant_session': 'Qoermw7a%2FTMRzUSG518PLchm4czcZDwQsl59Vc3tJBc9LpiEdmeNSWqsc6SN6V3frMmmIun2NtOak911WMvEBA%3D%3D',
    'XSRF-TOKEN': 'eyJpdiI6IlR4T1g5UHFLTjRCVmV6cVk4WklacHc9PSIsInZhbHVlIjoiM21jT1l4SnkySGl6ZHRrNjJiS1hLaTA4TzZDd3drOXJqYmx3UitxWWNlR09oUEpGbnFQOTNvUTFEQUFaM29ibSIsIm1hYyI6IjAxMzlkYzZmOTBhNDZmZWI5M2I4ZWI3MTQ3ZjQ5NTRjZWVjNWJjYmQzNzJjMmRhMzA2NmJhNTRlYTRhOGE2YzUifQ%3D%3D',
    'jld_sess': 'eyJpdiI6IldwQ2dydUUxRU4zandZYkxzVzFzbVE9PSIsInZhbHVlIjoiWm1vUmNaTGI0RlNBSUVBZDZRK2xwZVwvdytNSGszMDA2UjBTdzJkdkpYQkNGdjhwQ0VXckowTXVSNnFTbFZiaE4iLCJtYWMiOiIyNTY5MTlkZjIyYTkzZDhjNzQwYWQxMzMyYTQxZTdhODBlOTExMzQ1OWQ5YjUwMjYwZjE3ZWIzM2MzZjUxZGEwIn0%3D',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://www.justia.com/lawyers/personal-injury/maine',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-arch': '"x86"',
    'sec-ch-ua-bitness': '"64"',
    'sec-ch-ua-full-version': '"149.0.7827.156"',
    'sec-ch-ua-full-version-list': '"Google Chrome";v="149.0.7827.156", "Chromium";v="149.0.7827.156", "Not)A;Brand";v="24.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    # 'cookie': 'referrer=https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg; cornell_lead=false; SESSJUSTIA=17mc41foh2ls48lifuohqjo500; j_cookie_profiles_saved={}; j_cookie_profiles_compare={}; marketing_sess=eyJpdiI6Ikl2UWdnbU1PXC9BYXhhamZER1h5Mm9nPT0iLCJ2YWx1ZSI6IlI2WVFlMGQ3MkRRZ2Yyd2N0M3ZuSjVmZ1N1cW80TCt5b2tzVlg1Y3FYVENZTGhqZUV2YWFQWVhHYlZnUjFpdUwiLCJtYWMiOiIxYTJmMjU2MzQ3ODA0NzExYTcxNWUzNGE5ZDNkNDhiYzNiNjlhZjE5MzY0MTI5MGJmNmI1YTA3MTk1MTI3N2IyIn0%3D; j_cookie_profiles_rv=%7B%221006324%22%3A1782366389973%2C%221497164%22%3A1782362524440%2C%221823280%22%3A1782304735707%2C%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D; jtime=1782367409; jlisting_location=a%3A11%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2245.23401950%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-68.97571400%22%3Bs%3A4%3A%22city%22%3BN%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22ME%22%3Bs%3A9%3A%22statefull%22%3Bs%3A5%3A%22Maine%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2220%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A5%3A%22Maine%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A5%3A%22maine%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D; cf_clearance=Moum7hgQK7JqMJybyS0Zz6LZRkDV.RmcnBvh7Tw4Vvo-1782375859-1.2.1.1-_Z7.26185PXkf2jbjDu3bkWb3CxgcadYvfLZI9YcT7L2Zks5QdBbL.00BzDGf6y8Yd8lmir9Azka90sCaoCVMoYLBjluGbWEbSuSVVxh08Lr0.sZHijHBnB2EBUvz1Dipr_Co_54OMRrtS3w9jBHnz09STzgFi.WC7i9r.RxMw8mvpZSFLw8U.ZhZrx2HxvcQkjJ2S3B5lAXkPZ7EAwLwR6eGGXiwN02B5VgkRMn83DDjlMBPyxwDCtMdN1msSUMvWEoBTCG.vH5Q80mnyHBjhFi1FU7G8X2cIfQQAxNwcJrjX.jW9YIDr6jEtj80yxydY_gdd77WGUDy.ftUqOVRKmEFoPOv5fP5AioJtczoaKuJ_WMF9nlPq1rRXkbk2ms.RSKKSC22jVjvKKNQMUQ8u0.3hln.2WNUvVfGfSMfGtC5zLaUsPxjbOhaOomZXuZ; __cf_bm=AiD71jgoOBHC_4lY.Xpc1rQENEqYkz8g1tMtAG8rRps-1782375859.4364934-1.0.1.1-DbX7l8hAhI7H39BEv72WCDPajms5nXU856UEsytYkko4sPhhxVvywaDloT881kasfTNPHuOnxUmEKx7sggHkarDphpL4XScga9gtRNMMLmqcyarM4Tk0OMbxUSqGOA7W; jll_history=%7B%22ts%22%3A1782375858%2C%22cnt%22%3A2%7D; f-jtime=133; search_assistant_session=Qoermw7a%2FTMRzUSG518PLchm4czcZDwQsl59Vc3tJBc9LpiEdmeNSWqsc6SN6V3frMmmIun2NtOak911WMvEBA%3D%3D; XSRF-TOKEN=eyJpdiI6IlR4T1g5UHFLTjRCVmV6cVk4WklacHc9PSIsInZhbHVlIjoiM21jT1l4SnkySGl6ZHRrNjJiS1hLaTA4TzZDd3drOXJqYmx3UitxWWNlR09oUEpGbnFQOTNvUTFEQUFaM29ibSIsIm1hYyI6IjAxMzlkYzZmOTBhNDZmZWI5M2I4ZWI3MTQ3ZjQ5NTRjZWVjNWJjYmQzNzJjMmRhMzA2NmJhNTRlYTRhOGE2YzUifQ%3D%3D; jld_sess=eyJpdiI6IldwQ2dydUUxRU4zandZYkxzVzFzbVE9PSIsInZhbHVlIjoiWm1vUmNaTGI0RlNBSUVBZDZRK2xwZVwvdytNSGszMDA2UjBTdzJkdkpYQkNGdjhwQ0VXckowTXVSNnFTbFZiaE4iLCJtYWMiOiIyNTY5MTlkZjIyYTkzZDhjNzQwYWQxMzMyYTQxZTdhODBlOTExMzQ1OWQ5YjUwMjYwZjE3ZWIzM2MzZjUxZGEwIn0%3D',
}

retries=3
all_lawters_urls=[]
db = JustiaDB()

for retry in range(retries):
    response = requests.get('https://www.justia.com/lawyers/personal-injury/maine/bath', cookies=cookies, headers=headers,impersonate='chrome120')
    print(response.status_code)
    with open("lawer_pages/lawer_pages.html",'wt',encoding='utf-8') as f:
        f.write(response.text)
        
    html_content=html.fromstring(response.text)
    lawyer_urls=html_content.xpath("//div[@class='core']//strong[@class]//a/@href")
    db.insert_urls(lawyer_urls)
    all_lawters_urls.extend(lawyer_urls)
    if response.status_code==200:
        print(all_lawters_urls)
        print(f"Inserted {len(lawyer_urls)} URLs")
        break


db.close()