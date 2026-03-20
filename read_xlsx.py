import openpyxl
wb = openpyxl.load_workbook(r'C:\Users\Williwaugh\Smartsheet\Hmm.xlsx')
for name in wb.sheetnames:
    ws = wb[name]
    if ws.max_row < 2:
        continue
    print(f'=== Sheet: {name} ===')
    headers = [ws.cell(1, c).value for c in range(1, ws.max_column + 1)]
    print(f'Headers: {headers}')
    print()
    for r in range(2, ws.max_row + 1):
        row_data = {}
        for c in range(1, ws.max_column + 1):
            val = ws.cell(r, c).value
            hdr = headers[c-1]
            if val is not None:
                row_data[hdr] = repr(val)
            fill = ws.cell(r, c).fill
            if fill and fill.fgColor and fill.fgColor.rgb and fill.fgColor.rgb != '00000000':
                row_data[str(hdr) + '_FILL'] = fill.fgColor.rgb
        if row_data:
            print(f'Row {r}: {row_data}')
    print()
    print('Conditional formatting rules:')
    for cf in ws.conditional_formatting:
        print(f'  Range: {cf}')
        for rule in cf.rules:
            rtype = rule.type
            formula = getattr(rule, 'formula', None)
            operator = getattr(rule, 'operator', None)
            dxfId = getattr(rule, 'dxfId', None)
            print(f'    Type: {rtype}, Formula: {formula}, Operator: {operator}, DxfId: {dxfId}')
    print()
