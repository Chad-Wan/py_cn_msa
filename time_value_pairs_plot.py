import docxtpl

point_dict = {
    'points':[
        ['K0+000', '396939.3', '4235613.91', '-', '-11.03', '-', '立管', '/', ''],
        ['K0+001', '396939.3', '4235613.91', '-', '-12.03', '-', '立管', '/', ''],
        ['K0+002', '396939.3', '4235613.91', '-', '-12.03', '-', '立管', '/', '']
    ]
}

doc = docxtpl.DocxTemplate("C:/Users/wanch/Desktop/文档自动化/demo.docx")

doc.render(point_dict)
doc.save("C:/Users/wanch/Desktop/文档自动化/result.docx")
