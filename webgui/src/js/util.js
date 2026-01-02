export function valuesTooltipText(entry) {
    let values = "";
    values += "binary: " + entry.values[0] + "\n";
    values += "unsigned decimal: " + entry.values[1] + "\n";
    values += "signed decimal: " + entry.values[3] + "\n";
    values += "hexadecimal: " + entry.values[2];
    return values;
}
