import requests
from curl_cffi import requests
from lxml import html 
from rich import print
from lawyer import all_lawters_urls
from parser_db import JustiaDB


cookies = {
    'referrer': 'https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg',
    'cornell_lead': 'false',
    'SESSJUSTIA': '17mc41foh2ls48lifuohqjo500',
    'j_cookie_profiles_saved': '{}',
    'j_cookie_profiles_compare': '{}',
    'search_assistant_session': 'Qoermw7a%2FTMRzUSG518PLchm4czcZDwQsl59Vc3tJBc9LpiEdmeNSWqsc6SN6V3frMmmIun2NtOak911WMvEBA%3D%3D',
    'jll_history': '%7B%22ts%22%3A1782375858%2C%22cnt%22%3A3%7D',
    'jlisting_location': 'a%3A21%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2243.86823600%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-69.80166800%22%3Bs%3A4%3A%22city%22%3Bs%3A4%3A%22Bath%22%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22ME%22%3Bs%3A9%3A%22statefull%22%3Bs%3A5%3A%22Maine%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A7%3A%22city_id%22%3Bs%3A4%3A%225070%22%3Bs%3A13%3A%22city_friendly%22%3Bs%3A4%3A%22bath%22%3Bs%3A6%3A%22county%22%3Bs%3A9%3A%22Sagadahoc%22%3Bs%3A9%3A%22county_id%22%3Bs%3A4%3A%221329%22%3Bs%3A15%3A%22county_friendly%22%3Bs%3A9%3A%22sagadahoc%22%3Bs%3A5%3A%22metro%22%3Bs%3A36%3A%22Portland-South+Portland-Biddeford+ME%22%3Bs%3A14%3A%22metro_friendly%22%3Bs%3A36%3A%22portland-south-portland-biddeford-me%22%3Bs%3A8%3A%22metro_id%22%3Bs%3A3%3A%22130%22%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2220%22%3Bs%3A9%3A%22cbsa_type%22%3Bs%3A5%3A%22Metro%22%3Bs%3A15%3A%22max_radius_full%22%3Bs%3A10%3A%220.00000000%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A8%3A%22Bath%2C+ME%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A5%3A%22maine%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D',
    'cf_clearance': 'WYQAeBW1b330iSot4PI3kSs4004JQ9wZo5zT1urdMLA-1782377285-1.2.1.1-ncaH4LBkh5kWU.PuPNcUjhEU_tnMQV5tLTloXc_D2MG5r3kvZ0rCOHw5xjFy8QZhkgNO9EV8NtKKe_cmgkkPsCPMDRPIcOsU1lBkNhxHPpLNnd7DHZh3jIns_RsYWKV.ne_qoGDKchT0.gXDkrW1XUYx2lsblI_Tdm0Sl26FDqLnv5Tod5FuSqs0yOdWx1f5aCQu3WhSa3b.k71.y.ukhL1w3M0baxRyNixoCjpgpJf01.VEFP7.ImQj6Y3f4oBqxkogvHVFxl28T8qSNXLeQ9l8G3nnWspmPQZ62oZJK3TnmriplRvSw.b0KofgsqgZvizCRx7XJ_THmbFvGCfbOlnbBI9bO.RBujbvBsuCDjHDc9YcMYK9ntj61wJduZLSx4o4wnlIgktUJyu6iIiUf2HwmMS8Q93ozbkb1XHzoRSAPAJyhYBk7ORzmZsr2eP6',
    '__cf_bm': '9i3Zc4Hf9V3duYFUDeiIEMI04B_PuiF1C7KbfbwMgrI-1782377285.544497-1.0.1.1-o7.7xXdV.jt0VP61V3HIICZrpjIYe3.dnBceVyMtrCyHSX4db1B6a_r9qXFhZaDKk8.GZ6n_esrZMzSu3NzZqn7Fe2V8sHj7C97R.Z.yUNNNVXTiFJz21c0In97KrjPN',
    'j_cookie_profiles_rv': '%7B%221497164%22%3A1782377284697%2C%221006324%22%3A1782366389973%2C%221823280%22%3A1782304735707%2C%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D',
    'XSRF-TOKEN': 'eyJpdiI6IllYQ1AwSGJkUTJ0aU8wK1N2aE8ydXc9PSIsInZhbHVlIjoiNVdGa0h2MGl0cVFFZmJOSHBmYnJGdVlXb0ZpS3JaOXZ0anBBeWRTZ2kxSlhmUCs1NXdpemVoSG9sRDZiTXNzZiIsIm1hYyI6ImYxMWIwNDMxY2Q3YTE1NWMwZDU0N2EzMGExYmMzYjJlYTRkOTlkNzVmODYzNjNiYmNjNTEwOWVlN2MxOTNlYTEifQ%3D%3D',
    'jld_sess': 'eyJpdiI6IlUzdUhQUVwvUTdnTmtJcFVLMjBjXC9IZz09IiwidmFsdWUiOiIwQzMreFg4RVhZXC9vMVI4YmhubkR4VUg0XC8yWDZ3UWZGNGU0bHN1VDlpNFZYVk9lQzRwR1dCazhDSlFiTFVRMUsiLCJtYWMiOiJhYThjMjFhZDAxMjg0MGU4MmQ1OTZmOTE4MDI0YzZkODE2ZTU0YjQ2NDk4NjY2MmVlYmVkYmUyODhmNDFjZDUyIn0%3D',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://www.justia.com/lawyers/personal-injury/maine/bath',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-site',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    # 'cookie': 'referrer=https://www.justia.com/?__cf_chl_tk=AszE80IPEj88aEI2Zb7EQZdPwG_THxyCySZTF7Y7UMk-1782280292-1.0.1.1-lAnYNso79xPZEbzkWj3zKPVnbZPHdJVm1EsIjjXcJBg; cornell_lead=false; SESSJUSTIA=17mc41foh2ls48lifuohqjo500; j_cookie_profiles_saved={}; j_cookie_profiles_compare={}; search_assistant_session=Qoermw7a%2FTMRzUSG518PLchm4czcZDwQsl59Vc3tJBc9LpiEdmeNSWqsc6SN6V3frMmmIun2NtOak911WMvEBA%3D%3D; jll_history=%7B%22ts%22%3A1782375858%2C%22cnt%22%3A3%7D; jlisting_location=a%3A21%3A%7Bs%3A8%3A%22latitude%22%3Bs%3A11%3A%2243.86823600%22%3Bs%3A9%3A%22longitude%22%3Bs%3A12%3A%22-69.80166800%22%3Bs%3A4%3A%22city%22%3Bs%3A4%3A%22Bath%22%3Bs%3A5%3A%22state%22%3Bs%3A2%3A%22ME%22%3Bs%3A9%3A%22statefull%22%3Bs%3A5%3A%22Maine%22%3Bs%3A6%3A%22noloid%22%3BN%3Bs%3A7%3A%22city_id%22%3Bs%3A4%3A%225070%22%3Bs%3A13%3A%22city_friendly%22%3Bs%3A4%3A%22bath%22%3Bs%3A6%3A%22county%22%3Bs%3A9%3A%22Sagadahoc%22%3Bs%3A9%3A%22county_id%22%3Bs%3A4%3A%221329%22%3Bs%3A15%3A%22county_friendly%22%3Bs%3A9%3A%22sagadahoc%22%3Bs%3A5%3A%22metro%22%3Bs%3A36%3A%22Portland-South+Portland-Biddeford+ME%22%3Bs%3A14%3A%22metro_friendly%22%3Bs%3A36%3A%22portland-south-portland-biddeford-me%22%3Bs%3A8%3A%22metro_id%22%3Bs%3A3%3A%22130%22%3Bs%3A8%3A%22state_id%22%3Bs%3A2%3A%2220%22%3Bs%3A9%3A%22cbsa_type%22%3Bs%3A5%3A%22Metro%22%3Bs%3A15%3A%22max_radius_full%22%3Bs%3A10%3A%220.00000000%22%3Bs%3A9%3A%22mapstring%22%3Bs%3A8%3A%22Bath%2C+ME%22%3Bs%3A14%3A%22state_friendly%22%3Bs%3A5%3A%22maine%22%3Bs%3A13%3A%22practice_area%22%3Bs%3A15%3A%22personal-injury%22%3Bs%3A16%3A%22practice_area_id%22%3Bs%3A3%3A%22230%22%3B%7D; cf_clearance=WYQAeBW1b330iSot4PI3kSs4004JQ9wZo5zT1urdMLA-1782377285-1.2.1.1-ncaH4LBkh5kWU.PuPNcUjhEU_tnMQV5tLTloXc_D2MG5r3kvZ0rCOHw5xjFy8QZhkgNO9EV8NtKKe_cmgkkPsCPMDRPIcOsU1lBkNhxHPpLNnd7DHZh3jIns_RsYWKV.ne_qoGDKchT0.gXDkrW1XUYx2lsblI_Tdm0Sl26FDqLnv5Tod5FuSqs0yOdWx1f5aCQu3WhSa3b.k71.y.ukhL1w3M0baxRyNixoCjpgpJf01.VEFP7.ImQj6Y3f4oBqxkogvHVFxl28T8qSNXLeQ9l8G3nnWspmPQZ62oZJK3TnmriplRvSw.b0KofgsqgZvizCRx7XJ_THmbFvGCfbOlnbBI9bO.RBujbvBsuCDjHDc9YcMYK9ntj61wJduZLSx4o4wnlIgktUJyu6iIiUf2HwmMS8Q93ozbkb1XHzoRSAPAJyhYBk7ORzmZsr2eP6; __cf_bm=9i3Zc4Hf9V3duYFUDeiIEMI04B_PuiF1C7KbfbwMgrI-1782377285.544497-1.0.1.1-o7.7xXdV.jt0VP61V3HIICZrpjIYe3.dnBceVyMtrCyHSX4db1B6a_r9qXFhZaDKk8.GZ6n_esrZMzSu3NzZqn7Fe2V8sHj7C97R.Z.yUNNNVXTiFJz21c0In97KrjPN; j_cookie_profiles_rv=%7B%221497164%22%3A1782377284697%2C%221006324%22%3A1782366389973%2C%221823280%22%3A1782304735707%2C%221558048%22%3A1782282610811%2C%221495723%22%3A1782282090792%2C%221528174%22%3A1782281350435%2C%221670963%22%3A1782280460347%7D; XSRF-TOKEN=eyJpdiI6IllYQ1AwSGJkUTJ0aU8wK1N2aE8ydXc9PSIsInZhbHVlIjoiNVdGa0h2MGl0cVFFZmJOSHBmYnJGdVlXb0ZpS3JaOXZ0anBBeWRTZ2kxSlhmUCs1NXdpemVoSG9sRDZiTXNzZiIsIm1hYyI6ImYxMWIwNDMxY2Q3YTE1NWMwZDU0N2EzMGExYmMzYjJlYTRkOTlkNzVmODYzNjNiYmNjNTEwOWVlN2MxOTNlYTEifQ%3D%3D; jld_sess=eyJpdiI6IlUzdUhQUVwvUTdnTmtJcFVLMjBjXC9IZz09IiwidmFsdWUiOiIwQzMreFg4RVhZXC9vMVI4YmhubkR4VUg0XC8yWDZ3UWZGNGU0bHN1VDlpNFZYVk9lQzRwR1dCazhDSlFiTFVRMUsiLCJtYWMiOiJhYThjMjFhZDAxMjg0MGU4MmQ1OTZmOTE4MDI0YzZkODE2ZTU0YjQ2NDk4NjY2MmVlYmVkYmUyODhmNDFjZDUyIn0%3D',
}


all_details=[]
db = JustiaDB()

for url in all_lawters_urls:
    for retry in range(3):
            response = requests.get(url,cookies=cookies,headers=headers,impersonate="chrome120")
            lawyer_id = url.split("-")[-1]
            if response.status_code==200:
                with open(f"details_pages/content{lawyer_id}.html",'w',encoding='utf-8') as f:
                    f.write(response.text)
                   
                html_content = html.fromstring(response.text) 
                
                telephone_path = html_content.xpath("//strong[contains(text(), 'Telephone')]")

  
                contact_name = html_content.xpath("normalize-space(//section[@class='lawyer-summary']//h1)")
                if telephone_path:
                    contact_phone_number = ''.join(telephone_path[0].xpath("./following-sibling::span/text()"))
                else:
                    contact_phone_number = ""
                contact_role = ','.join(html_content.xpath("//div[@id='associations']//dt//span/text()"))
                contact_practice_areas = ','.join(html_content.xpath("//div[@class='has-no-list-styles']//dl[@class='description-list']//dt[@class='dsc-term']//strong//text()"))               
                
                lawyer_details={
                    "contact_name": contact_name,
                    "contact_phone_number": contact_phone_number,
                    "contact_role": contact_role,
                    "source": "https://lawyers.justia.com",
                    "contact_practice_areas": contact_practice_areas,
                    "contact_source_link": response.url
                }
                print("="*50)
                print(response.url)
                print(lawyer_details)
                db.insert_lawyer(lawyer_details)

                break
db.close()

            
            
            

