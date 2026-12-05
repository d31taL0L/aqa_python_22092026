import xml.etree.ElementTree as ET
import logging
import sys

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    stream=sys.stdout)

logger = logging.getLogger("xml_logger")

def find_incoming_by_group(xml_path, number_value):
    data = ET.parse(xml_path)
    groups = data.findall("group")
    for item in groups:
        number = item.find("number")
        incoming = item.find("timingExbytes/incoming")

        if number.text == str(number_value):
            if incoming is not None:
                return incoming.text
            else:
                return None

    return None


if __name__ == "__main__":
    numbers = [0, 1, 3]
    for number in numbers:
        result = find_incoming_by_group("ideas_for_test/work_with_xml/groups.xml", number)
        logger.info(f"Group {number}: {result}")