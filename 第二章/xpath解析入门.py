#xpath 是在XML中搜索内容的一门语言
#html是xml的一个子集
#安装lxml模块  pip install lxml -i xxxx

xml='''
<book>
    <id>1</id>
    <name>野花遍地香</name>
    <price>1.23</price>
    <nick>臭豆腐</nick>
    <author>
        <nick id = '10086'>周大强</nick>
        <nick id = '10010'>周芷若</nick>
        <nick class='joy'>周杰伦</nick>
        <nick class='jolin'>蔡依林</nick>
        <div>
            <nick>热热热热1</nick>
        </div>
        <span>
            <nick>热热热热2</nick>
        </span>
    </author>
    <partner>
        <nick id = 'ppc'>胖胖陈</nick>
        <nick id = 'ppbc'>胖胖不陈</nick>
    </partner>
</book>
'''
from lxml import etree
tree = etree.XML(xml)
#result = tree.xpath('/book')  #  / 表示层级关系，第一个 / 是根节点
#找野花遍地香
#result = tree.xpath('/book/name')
#result = tree.xpath('/book/name/text()')  #用text拿到对应文本
#将author里nick全都拿出来
#result = tree.xpath('/book/author//nick/text()')  # //后代,查看author的所有后代  ['周大强', '周芷若', '周杰伦', '蔡依林', '热热热热1', '热热热热2', '热热热热3']
#result = tree.xpath('/book/author/*/nick/text()')  # * 任意的节点，通配符  ['热热热热1', '热热热热2']
#author/*/nick  表示author下任意的节点
result = tree.xpath('/book//nick/text()')  #拿出所有的nick
print(result)


