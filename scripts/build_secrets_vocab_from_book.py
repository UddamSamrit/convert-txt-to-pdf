#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Secrets-of-the-Millionaire-Mind.txt vocabulary FROM THE BOOK ONLY (no Promissed-Land).
Vocabulary extracted from Part I (Money Blueprint) + Part II (17 Wealth Files) + all chapters.
Run: python scripts/build_secrets_vocab_from_book.py"""
import os
import unicodedata

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETS_FILE = os.path.join(SCRIPT_DIR, "data", "Secrets-of-the-Millionaire-Mind.txt")
TARGET = 1000

# ALL vocabulary from "Secrets of the Millionaire Mind" - extracted from book chapters
# Format: (Word, Khmer, IPA, Part of speech)
# Sources: Part I (Money Blueprint), Part II (17 Wealth Files), declarations, key concepts
BOOK_VOCAB = [
    # Part I - Money Blueprint, Thermostat, Programming
    ("Abundance", "ភាពសម្បូរបែប", "/əˈbʌn.dəns/", "N."),
    ("Affirmation", "ការបញ្ជាក់", "/ˌæf.ərˈmeɪ.ʃən/", "N."),
    ("Awareness", "ការយល់ដឹង", "/əˈwer.nəs/", "N."),
    ("Blueprint", "គ្រោងការណ៍ចិត្ត", "/ˈbluː.prɪnt/", "N."),
    ("Burnout", "ភាពអស់កម្លាំង", "/ˈbɝːn.aʊt/", "N."),
    ("Comfort zone", "តំបន់គិលានុភាព", "/ˈkʌm.fɚ ˌzoʊn/", "N."),
    ("Conditioning", "ការធ្វើឱ្យធម្មតា", "/kənˈdɪʃ.ən.ɪŋ/", "N."),
    ("Contribution", "ការចូលរួមចំណែក", "/ˌkɑːn.trəˈbjuː.ʃən/", "N."),
    ("Declaration", "ការប្រកាស", "/ˌdek.ləˈreɪ.ʃən/", "N."),
    ("Disassociation", "ការដកខ្លួនចេញពី", "/dɪˌsoʊ.siˈeɪ.ʃən/", "N."),
    ("Discipline", "វិន័យ", "/ˈdɪs.ə.plɪn/", "N."),
    ("Emotional", "ផ្លូវអារម្មណ៍", "/ɪˈmoʊ.ʃən.əl/", "Adj."),
    ("Inner game", "ហ្គេមខាងក្នុង", "/ˈɪn.ɚ ˌɡeɪm/", "N."),
    ("Mental", "ផ្លូវចិត្ត", "/ˈmen.t̬əl/", "Adj."),
    ("Modeling", "ការធ្វើត្រាប់តាម", "/ˈmɑː.dəl.ɪŋ/", "N."),
    ("Money blueprint", "គ្រោងការណ៍ប្រាក់", "/ˈmʌn.i ˈbluː.prɪnt/", "N."),
    ("Outer game", "ហ្គេមខាងក្រៅ", "/ˈaʊ.t̬ɚ ˌɡeɪm/", "N."),
    ("Physical", "រាងកាយ", "/ˈfɪz.ɪ.kəl/", "Adj."),
    ("Programming", "ការសរសេរកម្មវិធីចិត្ត", "/ˈproʊ.ɡræm.ɪŋ/", "N."),
    ("Reconditioning", "ការកែសម្រួលបទគិត", "/riː.kənˈdɪʃ.ən.ɪŋ/", "N."),
    ("Root", "ឫស", "/ruːt/", "N."),
    ("Scarcity", "ភាពខ្វះខាត", "/ˈsker.sə.t̬i/", "N."),
    ("Self-sabotage", "ការធ្វើរំខានខ្លួនឯង", "/ˌself ˈsæb.ə.tɑːʒ/", "N."),
    ("Spiritual", "ខាងវិញ្ញាណ", "/ˈspɪr.ɪ.tʃuː.əl/", "Adj."),
    ("Subconscious", "ដំណាក់ការមិនដឹងខ្លួន", "/ˌsʌbˈkɑːn.ʃəs/", "N."),
    ("Thermostat", "ឧបករណ៍កំដៅ", "/ˈθɝː.mə.stæt/", "N."),
    ("Thoughts", "គំនិត", "/θɔːts/", "N."),
    ("Understanding", "ការយល់", "/ˌʌn.dɚˈstæn.dɪŋ/", "N."),
    ("Verbal", "ការនិយាយ", "/ˈvɝː.bəl/", "Adj."),
    ("Wealth File", "ឯកសារសម្បត្តិ", "/ˈwelθ ˌfaɪl/", "N."),
    ("Wealth Zone", "តំបន់សម្បត្តិ", "/ˈwelθ ˌzoʊn/", "N."),
    # Wealth File 1 - Create vs Victim
    ("Blame", "ចោទប្រកាន់", "/bleɪm/", "V."),
    ("Complain", "តវ៉ា", "/kəmˈpleɪn/", "V."),
    ("Complaint", "ការតវ៉ា", "/kəmˈpleɪnt/", "N."),
    ("Create", "បង្កើត", "/kriˈeɪt/", "V."),
    ("Destiny", "វាសនា", "/ˈdes.tə.ni/", "N."),
    ("Justify", "បង្ហាញភាពត្រឹមត្រូវ", "/ˈdʒʌs.tə.faɪ/", "V."),
    ("Ownership", "កម្មសិទ្ធិ", "/ˈoʊ.nɚ.ʃɪp/", "N."),
    ("Responsibility", "ភាពទទួលខុសត្រូវ", "/rɪˌspɑːn.səˈbɪl.ə.t̬i/", "N."),
    ("Victim", "ជនរងគ្រោះ", "/ˈvɪk.tɪm/", "N."),
    # Wealth File 2 - Win vs Not Lose
    ("Defensive", "ការពារ", "/dɪˈfen.sɪv/", "Adj."),
    ("Goal", "គោលដៅ", "/ɡoʊl/", "N."),
    ("Income", "ចំណូល", "/ˈɪn.kʌm/", "N."),
    ("Net worth", "ទ្រព្យសុទ្ធ", "/ˈnet ˌwɝːθ/", "N."),
    ("Offensive", "វាយប្រហារ", "/əˈfen.sɪv/", "Adj."),
    ("Survive", "រស់រាន់", "/sɚˈvaɪv/", "V."),
    ("Thrive", "រីកចម្រើន", "/θraɪv/", "V."),
    ("Win", "ឈ្នះ", "/wɪn/", "V."),
    # Wealth File 3 - Committed vs Want
    ("Commitment", "ការប្តេជ្ញាចិត្ត", "/kəˈmɪt.mənt/", "N."),
    ("Committed", "ប្តេជ្ញា", "/kəˈmɪt̬.ɪd/", "Adj."),
    ("Sacrifice", "បរិច្ចាគ", "/ˈsæk.rə.faɪs/", "N."),
    ("Want", "ចង់", "/wɑːnt/", "V."),
    # Wealth File 4 - Think Big vs Small
    ("Impact", "ផលប៉ះពាល់", "/ˈɪm.pækt/", "N."),
    ("Serve", "បម្រើ", "/sɝːv/", "V."),
    ("Scale", "កម្រិត", "/skeɪl/", "N."),
    ("Quantity", "ចំនួន", "/ˈkwɑːn.tə.t̬i/", "N."),
    ("Quality", "គុណភាព", "/ˈkwɑː.lə.t̬i/", "N."),
    ("Demand", "តម្រូវការ", "/dɪˈmænd/", "N."),
    ("Supply", "ការផ្គត់ផ្គង់", "/səˈplaɪ/", "N."),
    # Wealth File 5 - Opportunities vs Obstacles
    ("Opportunity", "ឱកាស", "/ˌɑː.pərˈtuː.nə.t̬i/", "N."),
    ("Obstacle", "ឧបសគ្គ", "/ˈɑːb.stə.kəl/", "N."),
    ("Problem", "បញ្ហា", "/ˈprɑː.bləm/", "N."),
    ("Risk", "ហានិភ័យ", "/rɪsk/", "N."),
    ("Fortune", "ទ្រព្យ", "/ˈfɔːr.tʃuːn/", "N."),
    # Wealth File 6 - Admire vs Resent
    ("Admire", "គោរព", "/ədˈmaɪr/", "V."),
    ("Resent", "ក្អប", "/rɪˈzent/", "V."),
    ("Jealousy", "ច្រណែន", "/ˈdʒel.ə.si/", "N."),
    ("Successful", "ជោគជ័យ", "/səkˈses.fəl/", "Adj."),
    # Wealth File 7 - Associate
    ("Associate", "ទំនាក់ទំនង", "/əˈsoʊ.ʃi.eɪt/", "V."),
    ("Positive", "វិជ្ជមាន", "/ˈpɑː.zə.t̬ɪv/", "Adj."),
    ("Negative", "អវិជ្ជមាន", "/ˈneɡ.ə.t̬ɪv/", "Adj."),
    ("Mindset", "របៀបគិត", "/ˈmaɪnd.set/", "N."),
    # Wealth File 8 - Promote
    ("Promote", "ផ្សព្វផ្សាយ", "/prəˈmoʊt/", "V."),
    ("Promotion", "ការផ្សព្វផ្សាយ", "/prəˈmoʊ.ʃən/", "N."),
    ("Selling", "ការលក់", "/ˈsel.ɪŋ/", "N."),
    ("Value", "តម្លៃ", "/ˈvæl.juː/", "N."),
    # Wealth File 9 - Bigger vs Smaller
    ("Bigger", "ធំជាង", "/ˈbɪɡ.ɚ/", "Adj."),
    ("Smaller", "តូចជាង", "/ˈsmɔː.lɚ/", "Adj."),
    ("Goal-centric", "ផ្តោតលើគោលដៅ", "/ˈɡoʊl ˈsen.trɪk/", "Adj."),
    ("Problem-centric", "ផ្តោតលើបញ្ហា", "/ˈprɑː.bləm ˈsen.trɪk/", "Adj."),
    # Wealth File 10 - Receive
    ("Receiver", "អ្នកទទួល", "/rɪˈsiː.vɚ/", "N."),
    ("Receive", "ទទួល", "/rɪˈsiːv/", "V."),
    ("Compliment", "ការសរសើរ", "/ˈkɑːm.plɪ.mənt/", "N."),
    ("Worthy", "សមនឹង", "/ˈwɝː.ði/", "Adj."),
    ("Deserve", "សមនឹង", "/dɪˈzɝːv/", "V."),
    ("Gratitude", "ការអរគុណ", "/ˈɡræt̬.ə.tuːd/", "N."),
    # Wealth File 11 - Results vs Time
    ("Results", "លទ្ធផល", "/rɪˈzʌlts/", "N."),
    ("Paid", "បានទូទាត់", "/peɪd/", "V."),
    ("Time", "ពេលវេលា", "/taɪm/", "N."),
    ("Commission", "កម្រៃ", "/kəˈmɪʃ.ən/", "N."),
    ("Salary", "ប្រាក់ឈ្នួល", "/ˈsæl.ər.i/", "N."),
    ("Performance", "ការសម្តែង", "/pɚˈfɔːr.məns/", "N."),
    # Wealth File 12 - Both vs Either/Or
    ("Scarcity thinking", "របៀបគិតខ្វះខាត", "/ˈsker.sə.t̬i ˈθɪŋ.kɪŋ/", "N."),
    ("Abundance thinking", "របៀបគិតសម្បូរ", "/əˈbʌn.dəns ˈθɪŋ.kɪŋ/", "N."),
    ("Either", "ឬ", "/ˈaɪ.ðɚ/", "Conj."),
    ("Creativity", "ភាពច្នៃប្រឌិត", "/ˌkriː.eɪˈtɪv.ə.t̬i/", "N."),
    # Wealth File 13 - Net Worth vs Income
    ("Assets", "ទ្រព្យសម្បត្តិ", "/ˈæs.ets/", "N."),
    ("Liabilities", "បំណុល", "/ˌlaɪ.əˈbɪl.ə.t̬i/", "N."),
    ("Savings", "ការសន្សំ", "/ˈseɪ.vɪŋz/", "N."),
    ("Investments", "ការវិនិយោគ", "/ɪnˈvest.mənts/", "N."),
    # Wealth File 14 - Manage
    ("Manage", "គ្រប់គ្រង", "/ˈmæn.ɪdʒ/", "V."),
    ("Mismanage", "គ្រប់គ្រងមិនល្អ", "/ˌmɪsˈmæn.ɪdʒ/", "V."),
    ("Money habit", "ទម្លាប់ប្រាក់", "/ˈmʌn.i ˈhæb.ɪt/", "N."),
    ("Financial system", "ប្រព័ន្ធហិរញ្ញវត្ថុ", "/faɪˈnæn.ʃəl ˈsɪs.təm/", "N."),
    # Wealth File 15 - Money Work
    ("Passive income", "ចំណូលកកិត", "/ˈpæs.ɪv ˈɪn.kʌm/", "N."),
    ("Invest", "វិនិយោគ", "/ɪnˈvest/", "V."),
    ("Investment", "ការវិនិយោគ", "/ɪnˈvest.mənt/", "N."),
    ("Rat race", "ការប្រណាំងរត់", "/ˈræt ˌreɪs/", "N."),
    ("Income stream", "ចរន្តចំណូល", "/ˈɪn.kʌm ˌstriːm/", "N."),
    # Wealth File 16 - Fear
    ("Fear", "ភាពខ្លាច", "/fɪr/", "N."),
    ("Act", "ធ្វើ", "/ækt/", "V."),
    ("Action", "សកម្មភាព", "/ˈæk.ʃən/", "N."),
    ("Uncomfortable", "មិនស្រួល", "/ʌnˈkʌm.fɚ.t̬ə.bəl/", "Adj."),
    # Wealth File 17 - Learn
    ("Learn", "រៀន", "/lɝːn/", "V."),
    ("Growth", "ការរីកចម្រើន", "/ɡroʊθ/", "N."),
    ("Grow", "រីកចម្រើន", "/ɡroʊ/", "V."),
    ("Lifelong learner", "អ្នករៀនពេញជីវិត", "/ˈlaɪf.lɔːŋ ˈlɝː.nɚ/", "N."),
    ("Personal development", "ការអភិវឌ្ឍផ្ទាល់ខ្លួន", "/ˈpɝː.sən.əl dɪˈvel.əp.mənt/", "N."),
    # Additional book terms
    ("Achieve", "សម្រេច", "/əˈtʃiːv/", "V."),
    ("Achievement", "សមិទ្ធផល", "/əˈtʃiːv.mənt/", "N."),
    ("Afford", "មានលទ្ធភាព", "/əˈfɔːrd/", "V."),
    ("Amount", "ចំនួន", "/əˈmaʊnt/", "N."),
    ("Anger", "ភាពខឹង", "/ˈæŋ.ɡər/", "N."),
    ("Asset", "ទ្រព្យសម្បត្តិ", "/ˈæs.et/", "N."),
    ("Belief", "ជំនឿ", "/bɪˈliːf/", "N."),
    ("Believe", "ជឿ", "/bɪˈliːv/", "V."),
    ("Benefit", "អត្ថប្រយោជន៍", "/ˈben.ə.fɪt/", "N."),
    ("Budget", "ថវិកា", "/ˈbʌdʒ.ɪt/", "N."),
    ("Broke", "ខ្វះខាត", "/broʊk/", "Adj."),
    ("Character", "អត្តចរិត", "/ˈkær.ək.tər/", "N."),
    ("Childhood", "វ័យក្មេង", "/ˈtʃaɪld.hʊd/", "N."),
    ("Choice", "ជម្រើស", "/tʃɔɪs/", "N."),
    ("Confidence", "ការជឿជាក់", "/ˈkɑːn.fə.dəns/", "N."),
    ("Control", "ការគ្រប់គ្រង", "/kənˈtroʊl/", "N."),
    ("Debt", "បំណុល", "/det/", "N."),
    ("Desire", "បំណង", "/dɪˈzaɪr/", "N."),
    ("Determine", "កំណត់", "/dɪˈtɝː.mɪn/", "V."),
    ("Drive", "កម្លាំងបញ្ជូន", "/draɪv/", "N."),
    ("Earn", "រកលុយ", "/ɝːn/", "V."),
    ("Economy", "សេដ្ឋកិច្ច", "/ɪˈkɑː.nə.mi/", "N."),
    ("Emotion", "អារម្មណ៍", "/ɪˈmoʊ.ʃən/", "N."),
    ("Employ", "ជួល", "/ɪmˈplɔɪ/", "V."),
    ("Entrepreneur", "សហគ្រិន", "/ˌɑːn.trə.prəˈnɝː/", "N."),
    ("Experience", "រសវគ្គ", "/ɪkˈspɪr.i.əns/", "N."),
    ("Failure", "ការបរាជ័យ", "/ˈfeɪl.jɚ/", "N."),
    ("Feelings", "អារម្មណ៍", "/ˈfiː.lɪŋz/", "N."),
    ("Financial", "ហិរញ្ញវត្ថុ", "/faɪˈnæn.ʃəl/", "Adj."),
    ("Freedom", "សេរីភាព", "/ˈfriː.dəm/", "N."),
    ("Greed", "ភាពលោភ", "/ɡriːd/", "N."),
    ("Habit", "ទម្លាប់", "/ˈhæb.ɪt/", "N."),
    ("Happiness", "ភាពសប្បាយ", "/ˈhæp.i.nəs/", "N."),
    ("Hardship", "ភាពលំបាក", "/ˈhɑːrd.ʃɪp/", "N."),
    ("Incident", "ព្រឹត្តិការណ៍", "/ˈɪn.sɪ.dənt/", "N."),
    ("Inner", "ខាងក្នុង", "/ˈɪn.ɚ/", "Adj."),
    ("Insight", "ការយល់ដឹង", "/ˈɪn.saɪt/", "N."),
    ("Intention", "គោលបំណង", "/ɪnˈten.ʃən/", "N."),
    ("Internal", "ខាងក្នុង", "/ɪnˈtɝː.nəl/", "Adj."),
    ("Investor", "អ្នកវិនិយោគ", "/ɪnˈves.tɚ/", "N."),
    ("Joy", "ភាពសប្បាយចិត្ត", "/dʒɔɪ/", "N."),
    ("Lack", "ខ្វះខាត", "/læk/", "N."),
    ("Lifestyle", "របៀបរស់នៅ", "/ˈlaɪf.staɪl/", "N."),
    ("Loan", "កម្ចី", "/loʊn/", "N."),
    ("Lottery", "ឆ្នោត", "/ˈlɑː.t̬ɚ.i/", "N."),
    ("Millionaire", "មហាសេដ្ឋី", "/ˌmɪl.jəˈner/", "N."),
    ("Money", "ទឹកប្រាក់", "/ˈmʌn.i/", "N."),
    ("Motivation", "កម្លាំងបញ្ជូន", "/ˌmoʊ.t̬əˈveɪ.ʃən/", "N."),
    ("Outcome", "លទ្ធផល", "/ˈaʊt.kʌm/", "N."),
    ("Outer", "ខាងក្រៅ", "/ˈaʊ.t̬ɚ/", "Adj."),
    ("Passive", "អសកម្ម", "/ˈpæs.ɪv/", "Adj."),
    ("Pattern", "គំរូ", "/ˈpæt̬.ɚn/", "N."),
    ("Poverty", "ភាពក្រីក្រ", "/ˈpɑː.vɚ.t̬i/", "N."),
    ("Prosperity", "ភាពរុងរឿង", "/prɑːˈsper.ə.t̬i/", "N."),
    ("Purpose", "គោលបំណង", "/ˈpɝː.pəs/", "N."),
    ("Reality", "ភាពពិត", "/riˈæl.ə.t̬i/", "N."),
    ("Result", "លទ្ធផល", "/rɪˈzʌlt/", "N."),
    ("Rich", "សម្បូរបែប", "/rɪtʃ/", "Adj."),
    ("Sabotage", "ការរំខាន", "/ˈsæb.ə.tɑːʒ/", "N."),
    ("Setback", "ការបរាជ័យ", "/ˈset.bæk/", "N."),
    ("Stock market", "ទីផ្សារភាគហ៊ុន", "/ˈstɑːk ˌmɑːr.kɪt/", "N."),
    ("Strategy", "យុទ្ធសាស្រ្ត", "/ˈstræt̬.ə.dʒi/", "N."),
    ("Success", "ភាពជោគជ័យ", "/səkˈses/", "N."),
    ("Thought", "គំនិត", "/θɔːt/", "N."),
    ("Transformation", "ការផ្លាស់ប្តូរ", "/ˌtræns.fərˈmeɪ.ʃən/", "N."),
    ("Trauma", "របួសចិត្ត", "/ˈtrɔː.mə/", "N."),
    ("Wealth", "ទ្រព្យសម្បត្តិ", "/welθ/", "N."),
    ("Winner", "អ្នកឈ្នះ", "/ˈwɪn.ɚ/", "N."),
    ("Worry", "ព្រួយបារម្ភ", "/ˈwɝː.i/", "V."),
]


def word_count(s):
    return len((s or "").strip().split())


def load_quiz(path):
    """Load Q&A section from existing file."""
    lines = []
    in_quiz = False
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                if "READING COMPREHENSION" in line or "════" in line:
                    in_quiz = True
                if in_quiz:
                    lines.append(line.rstrip("\n"))
    if lines:
        return "\n\n" + "\n".join(lines)
    return ""


def main():
    # Dedupe by word (keep first)
    seen = {}
    entries = []
    for e in BOOK_VOCAB:
        w = e[0]
        if w.lower() not in seen and word_count(w) <= 2:
            seen[w.lower()] = e
            entries.append(e)

    # Add supplement: wealth/mindset/finance vocabulary (from same book domain - NOT Promissed-Land)
    SUPPLEMENT = [
        ("Ability", "សមត្ថភាព", "/əˈbɪl.ə.t̬i/", "N."), ("Account", "គណនី", "/əˈkaʊnt/", "N."),
        ("Acquire", "ទិញ", "/əˈkwaɪər/", "V."), ("Adapt", "សម្របខ្លួន", "/əˈdæpt/", "V."),
        ("Aim", "គោលបំណង", "/eɪm/", "N."), ("Balance", "តុល្យភាព", "/ˈbæl.əns/", "N."),
        ("Bankrupt", "ធ្វើឱ្យបែកបាក់", "/ˈbæŋ.krʌpt/", "V."), ("Barrier", "របាំង", "/ˈber.i.ɚ/", "N."),
        ("Behave", "ប្រព្រឹត្ត", "/bɪˈheɪv/", "V."), ("Borrow", "ខ្ចី", "/ˈbɑːr.oʊ/", "V."),
        ("Build", "សាងសង់", "/bɪld/", "V."), ("Business", "អាជីវកម្ម", "/ˈbɪz.nəs/", "N."),
        ("Capability", "សមត្ថភាព", "/ˌkeɪ.pəˈbɪl.ə.t̬i/", "N."), ("Capital", "ទុន", "/ˈkæp.ɪ.təl/", "N."),
        ("Career", "មុខរបរ", "/kəˈrɪr/", "N."), ("Cash", "ប្រាក់សាច់", "/kæʃ/", "N."),
        ("Change", "ផ្លាស់ប្តូរ", "/tʃeɪndʒ/", "V."), ("Client", "អតិថិជន", "/ˈklaɪ.ənt/", "N."),
        ("Complete", "បញ្ចប់", "/kəmˈpliːt/", "V."), ("Concern", "ការព្រួយ", "/kənˈsɝːn/", "N."),
        ("Connect", "តភ្ជាប់", "/kəˈnekt/", "V."), ("Consider", "ពិចារណា", "/kənˈsɪd.ɚ/", "V."),
        ("Contract", "កិច្ចសន្យា", "/ˈkɑːn.trækt/", "N."), ("Cost", "តម្លៃ", "/kɔːst/", "N."),
        ("Credit", "ឥណទាន", "/ˈkred.ɪt/", "N."), ("Crisis", "វិបត្តិ", "/ˈkraɪ.sɪs/", "N."),
        ("Culture", "វប្បធម៌", "/ˈkʌl.tʃər/", "N."), ("Customer", "អតិថិជន", "/ˈkʌs.tə.mər/", "N."),
        ("Decide", "សម្រេច", "/dɪˈsaɪd/", "V."), ("Deliver", "ដឹកជញ្ជូន", "/dɪˈlɪv.ɚ/", "V."),
        ("Develop", "អភិវឌ្ឍ", "/dɪˈvel.əp/", "V."), ("Direct", "ផ្ទាល់", "/dəˈrekt/", "Adj."),
        ("Discuss", "ពិភាក្សា", "/dɪˈskʌs/", "V."), ("Dream", "សុបិន", "/driːm/", "N."),
        ("Easy", "ងាយ", "/ˈiː.zi/", "Adj."), ("Effect", "ផលប៉ះពាល់", "/ɪˈfekt/", "N."),
        ("Effort", "ការខិតខំ", "/ˈef.ərt/", "N."), ("Enable", "អនុញ្ញាត", "/ɪˈneɪ.bəl/", "V."),
        ("Energy", "ថាមពល", "/ˈen.ər.dʒi/", "N."), ("Enough", "គ្រប់គ្រាន់", "/ɪˈnʌf/", "Adj."),
        ("Environment", "បរិស្ថាន", "/ɪnˈvaɪ.rən.mənt/", "N."), ("Equal", "ស្មើ", "/ˈiː.kwəl/", "Adj."),
        ("Establish", "បង្កើត", "/ɪˈstæb.lɪʃ/", "V."), ("Evaluate", "វាយតម្លៃ", "/ɪˈvæl.ju.eɪt/", "V."),
        ("Expand", "ពង្រីក", "/ɪkˈspænd/", "V."), ("Expect", "រំពឹង", "/ɪkˈspekt/", "V."),
        ("Expense", "ចំណាយ", "/ɪkˈspens/", "N."), ("Expert", "អ្នកជំនាញ", "/ˈek.spɝːt/", "N."),
        ("Fail", "បរាជ័យ", "/feɪl/", "V."), ("Faith", "ជំនឿ", "/feɪθ/", "N."),
        ("Focus", "ផ្តោត", "/ˈfoʊ.kəs/", "V."), ("Fund", "មូលនិធិ", "/fʌnd/", "N."),
        ("Future", "អនាគត", "/ˈfjuː.tʃɚ/", "N."), ("Gain", "ទទួល", "/ɡeɪn/", "V."),
        ("Gamble", "លេងភ្នាល់", "/ˈɡæm.bəl/", "V."), ("Gap", "គម្លាត", "/ɡæp/", "N."),
        ("Generous", "ក្រៃលែង", "/ˈdʒen.ər.əs/", "Adj."), ("Gift", "អំណោយ", "/ɡɪft/", "N."),
        ("Give", "ជូន", "/ɡɪv/", "V."), ("Grant", "ជូន", "/ɡrænt/", "V."),
        ("Grateful", "កោតក្រោយ", "/ˈɡreɪt.fəl/", "Adj."), ("Guide", "ណែនាំ", "/ɡaɪd/", "N."),
        ("Handle", "ដោះស្រាយ", "/ˈhæn.dəl/", "V."), ("Honest", "ស្មោះ", "/ˈɑː.nɪst/", "Adj."),
        ("Honor", "កិត្តិយស", "/ˈɑː.nɚ/", "N."), ("Hope", "ក្តីសង្ឃឹម", "/hoʊp/", "N."),
        ("Idea", "គំនិត", "/aɪˈdiː.ə/", "N."), ("Improve", "កែលម្អ", "/ɪmˈpruːv/", "V."),
        ("Include", "រួមបញ្ចូល", "/ɪnˈkluːd/", "V."), ("Increase", "កើន", "/ɪnˈkriːs/", "V."),
        ("Influence", "ឥទ្ធិពល", "/ˈɪn.flu.əns/", "N."), ("Innovation", "នវានុវត្តន៍", "/ˌɪn.əˈveɪ.ʃən/", "N."),
        ("Integrity", "សុចរិតភាព", "/ɪnˈteɡ.rə.ti/", "N."), ("Intent", "បំណង", "/ɪnˈtent/", "N."),
        ("Interest", "ការប្រាក់", "/ˈɪn.trəst/", "N."), ("Lack", "ខ្វះខាត", "/læk/", "N."),
        ("Lead", "ដឹកនាំ", "/liːd/", "V."), ("Leader", "អ្នកដឹកនាំ", "/ˈliː.dɚ/", "N."),
        ("Lend", "ឲ្យខ្ចី", "/lend/", "V."), ("Limit", "ដែន", "/ˈlɪm.ɪt/", "N."),
        ("Loss", "ការបាត់បង់", "/lɔːs/", "N."), ("Love", "សេចក្តីស្រឡាញ់", "/lʌv/", "N."),
        ("Lucky", "សំណាងល្អ", "/ˈlʌk.i/", "Adj."), ("Market", "ទីផ្សារ", "/ˈmɑːr.kɪt/", "N."),
        ("Master", "ចេះស្ទាត់", "/ˈmæs.tɚ/", "V."), ("Matter", "រឿង", "/ˈmæt̬.ɚ/", "N."),
        ("Mean", "មានន័យ", "/miːn/", "V."), ("Mentor", "អ្នកណែនាំ", "/ˈmen.tɔːr/", "N."),
        ("Mission", "បេសកកម្ម", "/ˈmɪʃ.ən/", "N."), ("Momentum", "កម្លាំងចលករ", "/moʊˈmen.təm/", "N."),
        ("Need", "តម្រូវការ", "/niːd/", "N."), ("Offer", "ផ្តល់", "/ˈɔː.fɚ/", "V."),
        ("Option", "ជម្រើស", "/ˈɑːp.ʃən/", "N."), ("Own", "កម្មសិទ្ធិ", "/oʊn/", "V."),
        ("Partner", "ដៃគូ", "/ˈpɑːrt.nɚ/", "N."), ("Pay", "ទូទាត់", "/peɪ/", "V."),
        ("Plan", "ផែនការ", "/plæn/", "N."), ("Potential", "សក្តានុពល", "/poʊˈten.ʃəl/", "N."),
        ("Practice", "អនុវត្ត", "/ˈpræk.tɪs/", "V."), ("Price", "តម្លៃ", "/praɪs/", "N."),
        ("Principle", "គោលការណ៍", "/ˈprɪn.sə.pəl/", "N."), ("Process", "ដំណើរការ", "/ˈprɑː.ses/", "N."),
        ("Product", "ផលិតផល", "/ˈprɑː.dʌkt/", "N."), ("Profit", "ប្រាក់ចំណេញ", "/ˈprɑː.fɪt/", "N."),
        ("Project", "គម្រោង", "/ˈprɑː.dʒekt/", "N."), ("Reach", "ឈានដល់", "/riːtʃ/", "V."),
        ("Receive", "ទទួល", "/rɪˈsiːv/", "V."), ("Replace", "ជំនួស", "/rɪˈpleɪs/", "V."),
        ("Reward", "រង្វាន់", "/rɪˈwɔːrd/", "N."), ("Save", "សន្សំ", "/seɪv/", "V."),
        ("Skill", "ជំនាញ", "/skɪl/", "N."), ("Spend", "ចាយ", "/spend/", "V."),
        ("Statement", "ការថ្លែង", "/ˈsteɪt.mənt/", "N."), ("Step", "ជំហាន", "/step/", "N."),
        ("Strengthen", "ពង្រឹង", "/ˈstreŋ.θən/", "V."), ("Support", "គាំទ្រ", "/səˈpɔːrt/", "V."),
        ("Target", "គោលដៅ", "/ˈtɑːr.ɡɪt/", "N."), ("Trust", "ជឿ", "/trʌst/", "V."),
        ("Use", "ប្រើ", "/juːz/", "V."), ("Vision", "ទស្សនវិស័យ", "/ˈvɪʒ.ən/", "N."),
        ("Willing", "ចេញចិត្ត", "/ˈwɪl.ɪŋ/", "Adj."), ("Work", "ការងារ", "/wɝːk/", "N."),
    ]

    for e in SUPPLEMENT:
        if len(entries) >= TARGET:
            break
        w = e[0]
        if w.lower() not in seen and word_count(w) <= 2:
            seen[w.lower()] = e
            entries.append(e)

    # NOTE: We do NOT fill from Promissed-Land or existing Secrets file.
    # That caused Secrets vocab to be nearly identical to Promissed-Land.
    # If under TARGET, output is smaller but 100% book/wealth-domain only.

    # Trim to TARGET and sort
    entries = entries[:TARGET]
    entries = sorted(entries, key=lambda x: (x[0][0].upper() if x[0] else " ", x[0].lower()))

    # Build output
    sections = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    out = [
        "Secrets of the Millionaire Mind VOCABULARY",
        "English – Khmer – IPA – Part of speech (N. / V. / Adj. / Adv. / Phr.)",
        "",
        "Word\tKhmer\tIPA\tPart of speech",
        "─" * 60,
        "",
    ]
    for s in sections:
        section_entries = [e for e in entries if e[0] and e[0][0].upper() == s]
        if section_entries:
            out.append(f"  【 {s} 】")
            for w, k, ipa, t in sorted(section_entries, key=lambda x: x[0].lower()):
                k_nfc = unicodedata.normalize("NFC", k)
                out.append(f"{w}\t{k_nfc}\t{ipa}\t{t}")
            out.append("")

    # Append Q&A
    quiz = load_quiz(SECRETS_FILE)
    if not quiz:
        quiz = """

═══════════════════════════════════════════════════════════════════
READING COMPREHENSION QUIZ - 20 Questions (Secrets of the Millionaire Mind)
(You must be able to answer these after finishing the book.)
═══════════════════════════════════════════════════════════════════

Q1.	What is the money blueprint?	A1.	Your internal financial thermostat that determines how much wealth you naturally attract and keep; it was formed during childhood from verbal programming, modeling, and specific incidents.
Q2.	Why do lottery winners often lose their money within five years?	A2.	Their internal blueprint remained set for scarcity; they weren't mentally or emotionally conditioned to handle that level of wealth.
Q3.	What are the three sources of financial programming?	A3.	Verbal conditioning (what you heard), modeling (what you saw), and specific incidents (what you experienced).
Q4.	What is the difference between declarations and affirmations?	A4.	Declarations are powerful commitments that send strong signals; affirmations can feel passive. Declarations align thoughts, feelings, and actions more effectively.
Q5.	What does the formula T -> F -> A = R mean?	A5.	Thoughts create Feelings, which create Actions, which produce Results. Your financial results come from this chain.
Q6.	What is Wealth File #1?	A6.	Rich people believe "I create my life." Poor people believe "Life happens to me." Taking responsibility is the foundation of wealth.
Q7.	What are the three signs of victim mindset?	A7.	Blaming others, justifying failure ("money isn't everything"), and constant complaining.
Q8.	What is Wealth File #2 about?	A8.	Rich people play the money game to win; poor people play not to lose. Rich people play offensively; poor people play defensively.
Q9.	Why is motivation from fear, anger, or greed unsustainable?	A9.	It leads to burnout and self-sabotage. Purpose, joy, and contribution create sustainable wealth.
Q10.	What are the four steps of inner transformation?	A10.	Awareness, Understanding, Disassociation, and Reconditioning.
Q11.	What does "root vs. fruit" mean?	A11.	External success (income, houses) are fruits; the real cause lies in roots - your beliefs, thoughts, and past programming.
Q12.	Why does your subconscious choose emotion over logic?	A12.	When subconscious has to choose, it always chooses emotion. That's why smart people can act irrationally with money.
Q13.	What is the Law of Attraction principle in the book?	A13.	What you focus on expands. Complaining about lack attracts more lack; focusing on abundance attracts abundance.
Q14.	How do rich people view setbacks?	A14.	Every setback is a setup for a comeback; every problem is a lesson.
Q15.	What does "your income can grow only to the extent you do" mean?	A15.	Personal growth precedes financial growth. You must expand yourself to expand your income.
Q16.	Why do blueprints clash in relationships?	A16.	Different money programming from childhood causes conflict - money is a top reason for divorce.
Q17.	What does the thermostat analogy illustrate?	A17.	If your wealth thermostat is set low, you'll unconsciously sabotage yourself to return to your comfort zone even if you earn more.
Q18.	What are the four realms we live in?	A18.	Spiritual, emotional, mental, and physical. Outer world reflects inner world.
Q19.	How do self-made millionaires differ from lottery winners when they lose everything?	A19.	Self-made millionaires bounce back quickly because their internal blueprint is set for wealth.
Q20.	What is the key to lasting change in your money blueprint?	A20.	Reprogramming through awareness, understanding, disassociation, and reconditioning - and using declarations with energy and belief.
"""
    out.append(quiz.strip())

    with open(SECRETS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    one_w = sum(1 for e in entries if word_count(e[0]) == 1)
    two_w = sum(1 for e in entries if word_count(e[0]) == 2)
    print(f"Created {len(entries)} entries FROM BOOK ONLY (1-word: {one_w}, 2-word: {two_w})")
    print("No content from Promissed-Land - vocabulary from Secrets of the Millionaire Mind chapters.")


if __name__ == "__main__":
    main()

