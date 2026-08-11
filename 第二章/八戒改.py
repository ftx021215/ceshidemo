from playwright.sync_api import sync_playwright
from lxml import etree
import time

def get_zbj_data(keyword="saas"):
    url = f"https://www.zbj.com/fw/?k={keyword}"
    with sync_playwright() as p:
        # headless=True 无头模式（不弹出浏览器窗口）
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36")
        page.goto(url, timeout=60*1000)
        # 等待JS加载完服务商列表
        time.sleep(4)
        html_text = page.content()
        browser.close()

    html = etree.HTML(html_text)
    # 不使用浏览器复制的超长绝对xpath，改用class匹配
    service_items = html.xpath('//div[contains(@class,"service-item")]')
    print(f"共抓到 {len(service_items)} 条服务商")

    result_list = []
    for item in service_items:
        # .// 在当前item节点下任意后代查找
        title = item.xpath('.//div[contains(@class,"title")]/@title')
        price = item.xpath('.//span[contains(@class,"price-num")]/text()')
        company = item.xpath('.//div[contains(@class,"shop-name")]/text()')

        info = {
            "title": title[0].strip() if title else None,
            "price": price[0].strip() if price else None,
            "company": company[0].strip() if company else None
        }
        result_list.append(info)
        print(info)
    return result_list


if __name__ == "__main__":
    data = get_zbj_data("saas")