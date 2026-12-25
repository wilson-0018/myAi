import unittest
from unittest.mock import patch
import update_stock_data as updater


class QuoteTests(unittest.TestCase):
    def test_pe_uses_decimal_dynamic_field_not_market_cap(self):
        rows = [{"f12":"603986", "f9":9.92, "f115":12.59, "f20":146419017102, "f21":139502704833,"f25":-2.58}]
        self.assertEqual(updater.parse_market_items(rows), {"603986":{"pe":9.92,"pe_ttm":12.59,"market_cap":146419017102,"ytd_pct":-2.58}})

    def test_missing_and_loss_values_are_not_live_pe(self):
        rows = [{"f12":"688008", "f9":"-", "f115":-3,"f25":0}, {"f12":"603986", "f9":float('inf'),"f115":20,"f20":0,"f25":-110}, {"f12":"513310","f9":12,"f115":12,"f20":10027963294,"f25":38.07}]
        self.assertEqual(updater.parse_market_items(rows), {"688008":{"pe":None,"pe_ttm":None,"market_cap":None,"ytd_pct":0},"603986":{"pe":None,"pe_ttm":20,"market_cap":None,"ytd_pct":None},"513310":{"pe":None,"pe_ttm":None,"market_cap":10027963294,"ytd_pct":38.07}})

    def test_quote_timestamp_comes_from_feed(self):
        fields = ['兆易创新','206.49','206.50','209.09'] + ['0']*26 + ['2026-12-25','09:41:57','00']
        data, date = updater.parse_sina_data('var hq_str_sh603986="'+','.join(fields)+'";')
        self.assertEqual(data['603986']['quote_time'], '2026-12-25 09:41:57')
        self.assertEqual(date, '2026-12-25')

if __name__ == '__main__': unittest.main()
