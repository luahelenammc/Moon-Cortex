# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from acquisition import total_cost,hard_status,budget_status,stock_claim,contact_node,compare_plans,validate_events

class Cost(unittest.TestCase):
    def test_decimal(self): self.assertEqual(total_cost({"a":"0.10","b":"0.20"})["total"],"0.30")
    def test_unknown(self): self.assertIsNone(total_cost({"a":"5","b":None})["total"])
    def test_zero(self): self.assertEqual(total_cost({"a":"0"})["total"],"0.00")
    def test_invalid(self):
        for a in [-1,2.0,"-1","NaN","1.001","1e2","1,00"]:
            with self.subTest(a=a),self.assertRaises(ValueError): total_cost({"a":a})
    def test_cap_excluded(self): self.assertEqual(budget_status(total_cost({"a":"20","b":None}),"10"),"excluded")
    def test_cap_uncertain(self): self.assertEqual(budget_status(total_cost({"a":"10","b":None}),"20"),"unresolved")
    def test_cap_equal(self): self.assertEqual(budget_status(total_cost({"a":"20"}),"20"),"pass")
class Evidence(unittest.TestCase):
    def test_fail(self): self.assertEqual(hard_status(["unknown","fail"]),"excluded")
    def test_unknown(self): self.assertEqual(hard_status(["pass","unknown"]),"unresolved")
    def test_pass(self): self.assertEqual(hard_status(["pass"]),"pass")
    def test_invalid(self):
        with self.assertRaises(ValueError): hard_status(["probably"])
    def test_catalogue(self): self.assertEqual(stock_claim("chain_catalogue",True,True),"lead")
    def test_branch_listing(self): self.assertEqual(stock_claim("branch_listing",True,True),"lead")
    def test_wrong_branch(self): self.assertEqual(stock_claim("seller_confirmation",True,False),"lead")
    def test_stale(self): self.assertEqual(stock_claim("seller_confirmation",False,True),"stale")
    def test_confirmation(self): self.assertEqual(stock_claim("seller_confirmation",True,True),"seller_confirmation")
    def test_purchase_not_stock(self): self.assertEqual(stock_claim("purchase",True,True),"historical_purchase")
class Contact(unittest.TestCase):
    def setUp(self):
        # Reserved fictional NANP 555-01xx numbers; never contacted.
        self.a={"id":"a","verified":True,"international":"+12025550101","domestic":"2025550101"}
        self.b={"id":"b","verified":True,"international":"+12025550102","domestic":"2025550102"}
    def test_order(self): self.assertEqual(contact_node(["b","a"],[self.a,self.b])["text"],"+12025550102\n+12025550101")
    def test_subset(self): self.assertEqual(contact_node(["b"],[self.a,self.b])["text"],"+12025550102")
    def test_dedup(self): self.assertEqual(contact_node(["a","c"],[self.a,dict(self.a,id="c")])["omitted"],[("c","duplicate number")])
    def test_unverified(self): self.assertEqual(contact_node(["a"],[dict(self.a,verified=False)])["text"],"")
    def test_missing(self): self.assertEqual(contact_node(["x"],[self.a])["omitted"],[("x","unverified")])
    def test_malformed(self): self.assertEqual(contact_node(["a"],[dict(self.a,international="+1 202")])["text"],"")
    def test_domestic(self): self.assertEqual(contact_node(["a"],[self.a],True)["text"],"2025550101")
    def test_no_guess(self): self.assertEqual(contact_node(["a"],[dict(self.a,domestic=None)],True)["text"],"")
    def test_ambiguous(self):
        with self.assertRaises(ValueError): contact_node(["a"],[self.a,self.a])
class Basket(unittest.TestCase):
    def p(self,id,components,hard=("pass",),coverage="confirmed"): return dict(id=id,components=components,hard=hard,coverage=coverage)
    def test_split(self): self.assertEqual(compare_plans([self.p("one",{"items":"63"}),self.p("split",{"items":"47","travel":"20"})])["lowest_confirmed"],["one"])
    def test_unknown(self):
        r=compare_plans([self.p("a",{"items":"9","delivery":None}),self.p("b",{"items":"20"})])
        self.assertEqual(r["lowest_confirmed"],["b"]); self.assertEqual(r["unresolved"],["a"])
    def test_incomplete(self): self.assertEqual(compare_plans([self.p("a",{"items":"2"},coverage="partial")])["lowest_confirmed"],[])
    def test_exclude(self): self.assertEqual(compare_plans([self.p("a",{"items":"2"},hard=("fail",))])["excluded"],["a"])
    def test_cap(self): self.assertEqual(compare_plans([self.p("a",{"items":"11"})],cap="10")["excluded"],["a"])
    def test_tie(self): self.assertEqual(compare_plans([self.p("a",{"items":"2"}),self.p("b",{"items":"2"})])["lowest_confirmed"],["a","b"])
class State(unittest.TestCase):
    def e(self,state,**kw): return dict(state=state,evidence="synthetic observation",**kw)
    def test_quote(self): self.assertEqual(validate_events([self.e("desired"),self.e("selected"),self.e("contacted"),self.e("quoted",price_kind="quoted",amount="8")]),"quoted")
    def test_direct(self): self.assertEqual(validate_events([self.e("desired"),self.e("selected"),self.e("acquired",price_kind="paid",amount="8")]),"acquired")
    def test_invalid(self):
        with self.assertRaises(ValueError): validate_events([self.e("desired"),self.e("acquired")])
    def test_benchmark(self):
        with self.assertRaises(ValueError): validate_events([self.e("desired"),self.e("selected"),self.e("quoted",price_kind="benchmark",amount="8")])
    def test_no_amount(self):
        with self.assertRaises(ValueError): validate_events([self.e("desired"),self.e("selected"),self.e("quoted",price_kind="quoted")])
    def test_no_evidence(self):
        with self.assertRaises(ValueError): validate_events([{"state":"desired","evidence":""}])
    def test_reopen(self): self.assertEqual(validate_events([self.e("desired"),self.e("discarded"),self.e("desired")]),"desired")
if __name__=="__main__": unittest.main()
