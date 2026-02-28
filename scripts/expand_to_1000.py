#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Expand Promissed-Land.txt to 1000 entries. Run: python scripts/expand_to_1000.py"""
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOCAB_FILE = os.path.join(SCRIPT_DIR, "data", "Promissed-Land.txt")

# New entries: (Word, Khmer, IPA, Type) - avoid duplicates with existing
NEW = [
    ("Account", "គណនី", "/əˈkaʊnt/", "N."), ("Accurate", "ជាក់លាក់", "/ˈæk.jər.ət/", "Adj."),
    ("Achieve", "សម្រេច", "/əˈtʃiːv/", "V."), ("Acquire", "ទិញ", "/əˈkwaɪər/", "V."),
    ("Actually", "ជាការពិត", "/ˈæk.tʃu.ə.li/", "Adv."), ("Adapt", "សម្របខ្លួន", "/əˈdæpt/", "V."),
    ("Adequate", "គ្រប់គ្រាន់", "/ˈæd.ə.kwət/", "Adj."), ("Adjustment", "ការកែលម្អ", "/əˈdʒʌst.mənt/", "N."),
    ("Adopt", "ទទួលយក", "/əˈdɑːpt/", "V."), ("Advance", "រីកចម្រើន", "/ədˈvæns/", "V."),
    ("Affect", "ផ្លាស់ប្តូរ", "/əˈfekt/", "V."), ("Afford", "មានលទ្ធភាព", "/əˈfɔːrd/", "V."),
    ("Agency", "ភ្នាក់ងារ", "/ˈeɪ.dʒən.si/", "N."), ("Ahead", "មុន", "/əˈhed/", "Adv."),
    ("Aim", "គោលបំណង", "/eɪm/", "N."), ("Air force", "កងទ័ពអាកាស", "/ˈer ˌfɔːrs/", "N."),
    ("Algorithm", "ក្បួនដោះស្រាយ", "/ˈæl.ɡə.rɪ.ðəm/", "N."), ("Allow", "អនុញ្ញាត", "/əˈlaʊ/", "V."),
    ("Alternative", "ជម្រើស", "/ɔːlˈtɝː.nə.t̬ɪv/", "N."), ("Ambassador", "ឯកអគ្គរដ្ឋទូត", "/æmˈbæs.ə.dər/", "N."),
    ("Annual", "ប្រចាំឆ្នាំ", "/ˈæn.ju.əl/", "Adj."), ("Apology", "ការសុំអភ័យទោស", "/əˈpɑː.lə.dʒi/", "N."),
    ("Appeal", "ការរកសោះ", "/əˈpiːl/", "N."), ("Approve", "អនុម័ត", "/əˈpruːv/", "V."),
    ("Archive", "ប័ណ្ណសារ", "/ˈɑːr.kaɪv/", "N."), ("Arm", "ដៃ", "/ɑːrm/", "N."),
    ("Arrangement", "ការរៀបចំ", "/əˈreɪndʒ.mənt/", "N."), ("Arrest", "ចាប់ខ្លួន", "/əˈrest/", "V."),
    ("Artificial", "សិប្បនិមិត្ត", "/ˌɑːr.təˈfɪʃ.əl/", "Adj."), ("Assessment", "ការវាយតម្លៃ", "/əˈses.mənt/", "N."),
    ("Asset", "ទ្រព្យសម្បត្តិ", "/ˈæs.et/", "N."), ("Assume", "សន្មត", "/əˈsuːm/", "V."),
    ("Assumption", "ការសន្មត", "/əˈsʌmp.ʃən/", "N."),     ("Athlete", "អ្នកកីឡា", "/ˈæθ.liːt/", "N."),
    ("Attend", "ចូលរួម", "/əˈtend/", "V."), ("Attorney", "អ្នកការពារ", "/əˈtɝː.ni/", "N."),
    ("Audit", "ការត្រវាត", "/ˈɔː.dɪt/", "N."), ("Authentic", "ពិត", "/ɔːˈθen.tɪk/", "Adj."),
    ("Automatic", "ស្វ័យប្រវត្តិ", "/ˌɔː.t̬əˈmæt̬.ɪk/", "Adj."), ("Aware", "ដឹង", "/əˈwer/", "Adj."),
    # B
    ("Barrier", "របាំង", "/ˈber.i.ɚ/", "N."), ("Base", "មូលដ្ឋាន", "/beɪs/", "N."),
    ("Battle", "សមរភ្វម", "/ˈbæt̬.əl/", "N."), ("Beauty", "សម្រស់", "/ˈbjuː.ti/", "N."),
    ("Behave", "ប្រព្រឹត្ត", "/bɪˈheɪv/", "V."), ("Belong", "ជាកម្មសិទ្ធិ", "/bɪˈlɔːŋ/", "V."),
    ("Beneath", "ក្រោម", "/bɪˈniːθ/", "Prep."), ("Beneficiary", "អ្នកទទួលផល", "/ˌben.əˈfɪʃ.i.er.i/", "N."),
    ("Betray", "ក្បត់", "/bɪˈtreɪ/", "V."), ("Beyond", "លើសពី", "/biˈjɑːnd/", "Prep."),
    ("Bias", "ភាពលំអៀង", "/ˈbaɪ.əs/", "N."), ("Birth", "កំណើត", "/bɝːθ/", "N."),
    ("Blame", "ចោទប្រកាន់", "/bleɪm/", "V."), ("Bomb", "គ្រាប់បែក", "/bɑːm/", "N."),
    ("Bond", "សន្តិភាព", "/bɑːnd/", "N."), ("Boundary", "ព្រំដែន", "/ˈbaʊn.dər.i/", "N."),
    ("Broadcast", "ផ្សាយ", "/ˈbrɔːd.kæst/", "V."), ("Budget", "ថវិកា", "/ˈbʌdʒ.ɪt/", "N."),
    ("Bureaucrat", "រដ្ឋបាល", "/ˈbjʊr.ə.kræt/", "N."), ("Button", "គ្រឿងចុច", "/ˈbʌt̬.ən/", "N."),
    # C
    ("Calculate", "គណនា", "/ˈkæl.kjə.leɪt/", "V."), ("Camp", "ជំរុំ", "/kæmp/", "N."),
    ("Capability", "សមត្ថភាព", "/ˌkeɪ.pəˈbɪl.ə.t̬i/", "N."), ("Capture", "ចាប់", "/ˈkæp.tʃɚ/", "V."),
    ("Carbon", "កាបូន", "/ˈkɑːr.bən/", "N."), ("Career", "មុខរបរ", "/kəˈrɪr/", "N."),
    ("Cargo", "ទំនិញ", "/ˈkɑːr.ɡoʊ/", "N."), ("Causal", "មូលហេតុ", "/ˈkɔː.zəl/", "Adj."),
    ("Celebrate", "ប្រារព្ធពិធី", "/ˈsel.ə.breɪt/", "V."), ("Cemetery", "រថាន", "/ˈsem.ə.ter.i/", "N."),
    ("Chairman", "ប្រធាន", "/ˈtʃer.mən/", "N."), ("Champion", "អ្នកឈ្នះ", "/ˈtʃæm.pi.ən/", "N."),
    ("Chaos", "ភាពរញ៉េរញ៉ៃ", "/ˈkeɪ.ɑːs/", "N."), ("Character", "អត្តចរិត", "/ˈkær.ək.tər/", "N."),
    ("Charity", "សប្បុរសធម៌", "/ˈtʃer.ə.ti/", "N."), ("Chemical", "រស", "/ˈkem.ɪ.kəl/", "N."),
    ("Chest", "ទ្រូង", "/tʃest/", "N."), ("Chief", "នាយក", "/tʃiːf/", "N."),
    ("Childhood", "វ័យក្មេង", "/ˈtʃaɪld.hʊd/", "N."), ("Circumstance", "ស្ថានភាព", "/ˈsɝː.kəm.stæns/", "N."),
    ("Civilian", "ប្រជាពលរដ្ឋ", "/sɪˈvɪl.jən/", "N."), ("Claim", "ទាមទារ", "/kleɪm/", "V."),
    ("Classroom", "បន្ទប់រៀន", "/ˈklæs.ruːm/", "N."), ("Climate", "អាកាសធាតុ", "/ˈklaɪ.mət/", "N."),
    ("Coal", "ធ្យូងថ្ម", "/koʊl/", "N."), ("Coast", "ឆ្នេរសមុទ្រ", "/koʊst/", "N."),
    ("Code", "លេខកូដ", "/koʊd/", "N."), ("Coin", "មាស", "/kɔɪn/", "N."),
    ("Collapse", "រលំ", "/kəˈlæps/", "V."), ("Colleague", "សមមិត្ត", "/ˈkɑː.liːɡ/", "N."),
    # D
    ("Dam", "ទំនប់", "/dæm/", "N."), ("Danger", "ហានិភ័យ", "/ˈdeɪn.dʒɚ/", "N."),
    ("Database", "មូលដ្ឋានទិន្នន័យ", "/ˈdeɪ.t̬ə.beɪs/", "N."), ("Daughter", "កូនស្រី", "/ˈdɔː.t̬ɚ/", "N."),
    ("Dawn", "ព្រឹក", "/dɔːn/", "N."), ("Deadline", "ថ្ងៃកំណត់", "/ˈded.laɪn/", "N."),
    ("Deal", "កិច្ចព្រមព្រៀង", "/diːl/", "N."), ("Debate", "ពិភាក្សា", "/dɪˈbeɪt/", "V."),
    ("Debt", "បំណុល", "/det/", "N."), ("Defendant", "ចុះកិច្ចសាលា", "/dɪˈfen.dənt/", "N."),
    ("Deficiency", "កង្វះ", "/dɪˈfɪʃ.ən.si/", "N."), ("Deliver", "ដឹកជញ្ជូន", "/dɪˈlɪv.ɚ/", "V."),
    ("Demand", "តម្រូវការ", "/dɪˈmænd/", "V."), ("Demonstrate", "បង្ហាញ", "/ˈdem.ən.streɪt/", "V."),
    ("Density", "ដង់ស៊ីតេ", "/ˈden.sə.t̬i/", "N."), ("Depart", "ចាកចេញ", "/dɪˈpɑːrt/", "V."),
    ("Dependent", "ពឹងផ្អែក", "/dɪˈpen.dənt/", "Adj."), ("Deposit", "ការដាក់ប្រាក់", "/dɪˈpɑː.zɪt/", "N."),
    ("Deputy", "អនុ", "/ˈdep.jə.t̬i/", "N."), ("Desert", "រនោះ", "/ˈdez.ɚt/", "N."),
    ("Deserve", "សមនឹង", "/dɪˈzɝːv/", "V."), ("Desire", "បំណង", "/dɪˈzaɪr/", "N."),
    ("Despite", "ទោះបី", "/dɪˈspaɪt/", "Prep."), ("Destroy", "បំផ្លាញ", "/dɪˈstrɔɪ/", "V."),
    ("Detain", "ឃុំខ្លួន", "/dɪˈteɪn/", "V."), ("Determine", "កំណត់", "/dɪˈtɝː.mɪn/", "V."),
    ("Device", "ឧបករណ៍", "/dɪˈvaɪs/", "N."), ("Dictator", "តារា", "/ˈdɪk.teɪ.t̬ɚ/", "N."),
    ("Diet", "អាហារ", "/ˈdaɪ.ət/", "N."), ("Dimension", "វិមាត្រ", "/daɪˈmen.ʃən/", "N."),
    ("Disagree", "មិនយល់ព្រម", "/ˌdɪs.əˈɡriː/", "V."), ("Disaster", "គ្រោះមហន្តរាយ", "/dɪˈzæs.tɚ/", "N."),
    ("Discharge", "ដោះលែង", "/dɪsˈtʃɑːrdʒ/", "V."), ("Discover", "រកឃើញ", "/dɪˈskʌv.ɚ/", "V."),
    ("Dismiss", "បណ្តេញ", "/dɪsˈmɪs/", "V."), ("Display", "បង្ហាញ", "/dɪˈspleɪ/", "V."),
    ("Dispute", "ជម្លោះ", "/dɪˈspjuːt/", "N."), ("Distribute", "ចែកចាយ", "/dɪˈstrɪb.juːt/", "V."),
    ("Diverse", "ចម្រុះ", "/daɪˈvɝːs/", "Adj."), ("Division", "ការបែកចែក", "/dɪˈvɪʒ.ən/", "N."),
    ("Divorce", "លែងលះ", "/dɪˈvɔːrs/", "N."), ("Domestic", "ក្នុងស្រុក", "/dəˈmes.tɪk/", "Adj."),
    ("Dominant", "កាន់តំណែង", "/ˈdɑː.mə.nənt/", "Adj."), ("Donate", "ជូន", "/ˈdoʊ.neɪt/", "V."),
    ("Draft", "សេចក្តីព្រាង", "/dræft/", "N."), ("Driver", "អ្នកបើកបរ", "/ˈdraɪ.vɚ/", "N."),
    ("Drought", "រាំងស្ងួត", "/draʊt/", "N."), ("Duration", "រយៈពេល", "/djʊˈreɪ.ʃən/", "N."),
    # E
    ("Eager", "ចេញចិត្ត", "/ˈiː.ɡɚ/", "Adj."), ("Earn", "រកលុយ", "/ɝːn/", "V."),
    ("Ease", "ងាយ", "/iːz/", "N."), ("Ecology", "អេកូឡូស៊ី", "/iˈkɑː.lə.dʒi/", "N."),
    ("Edge", "គែម", "/edʒ/", "N."), ("Edition", "កំណែ", "/əˈdɪʃ.ən/", "N."),
    ("Efficiency", "ប្រសិទ្ធភាព", "/əˈfɪʃ.ən.si/", "N."), ("Elderly", "ចំណាស់", "/ˈel.dɚ.li/", "Adj."),
    ("Elect", "ជ្រើសរើស", "/ɪˈlekt/", "V."), ("Eliminate", "លុប", "/ɪˈlɪm.ə.neɪt/", "V."),
    ("Embassy", "ទូតចត", "/ˈem.bə.si/", "N."), ("Emerge", "លេច", "/ɪˈmɝːdʒ/", "V."),
    ("Emission", "ការបញ្ចេញ", "/ɪˈmɪʃ.ən/", "N."), ("Emotion", "អារម្មណ៍", "/ɪˈmoʊ.ʃən/", "N."),
    ("Empire", "ចក្រភព", "/ˈem.paɪr/", "N."), ("Employ", "ជួល", "/ɪmˈplɔɪ/", "V."),
    ("Enable", "អនុញ្ញាត", "/ɪˈneɪ.bəl/", "V."), ("Enforce", "អនុវត្ត", "/ɪnˈfɔːrs/", "V."),
    ("Engage", "ចូលរួម", "/ɪnˈɡeɪdʒ/", "V."), ("Engine", "ម៉ាស៊ីន", "/ˈen.dʒɪn/", "N."),
    ("Enhance", "កែលម្អ", "/ɪnˈhæns/", "V."), ("Enormous", "ធំធន", "/ɪˈnɔːr.məs/", "Adj."),
    ("Ensure", "ធានា", "/ɪnˈʃʊr/", "V."), ("Entertain", "លេង", "/ˌen.t̬ɚˈteɪn/", "V."),
    ("Environment", "បរិស្ថាន", "/ɪnˈvaɪ.rən.mənt/", "N."), ("Episode", "វគ្គ", "/ˈep.ə.soʊd/", "N."),
    ("Equal", "ស្មើ", "/ˈiː.kwəl/", "Adj."), ("Escape", "ភាយ", "/ɪˈskeɪp/", "V."),
    ("Essential", "ចាំបាច់", "/ɪˈsen.ʃəl/", "Adj."), ("Establish", "បង្កើត", "/ɪˈstæb.lɪʃ/", "V."),
    ("Estimate", "ប៉ាន់ស្មាន", "/ˈes.tə.meɪt/", "V."), ("Ethnic", "ជនជាតិ", "/ˈeθ.nɪk/", "Adj."),
    ("Evaluate", "វាយតម្លៃ", "/ɪˈvæl.ju.eɪt/", "V."), ("Evidence", "ភស្តុតាង", "/ˈev.ɪ.dəns/", "N."),
    ("Evident", "ជាក់ស្តែង", "/ˈev.ə.dənt/", "Adj."), ("Exactly", "ពិតប្រាកដ", "/ɪɡˈzækt.li/", "Adv."),
    ("Examine", "ពិនិត្យ", "/ɪɡˈzæm.ɪn/", "V."), ("Except", "លើកលែង", "/ɪkˈsept/", "Prep."),
    ("Excessive", "លើស", "/ɪkˈses.ɪv/", "Adj."), ("Exchange", "ផ្លាស់ប្តូរ", "/ɪksˈtʃeɪndʒ/", "V."),
    ("Expand", "ពង្រីក", "/ɪkˈspænd/", "V."), ("Expect", "រំពឹង", "/ɪkˈspekt/", "V."),
    ("Expense", "ចំណាយ", "/ɪkˈspens/", "N."), ("Explode", "ផ្ទុះ", "/ɪkˈsploʊd/", "V."),
    ("Export", "នាំចេញ", "/ˈek.spɔːrt/", "V."), ("Extend", "បន្ថែម", "/ɪkˈstend/", "V."),
    ("Extent", "កម្រិត", "/ɪkˈstent/", "N."), ("Extra", "បន្ថែម", "/ˈek.strə/", "Adj."),
    ("Extract", "ទាញយក", "/ɪkˈstrækt/", "V."), ("Extraordinary", "ពិសេស", "/ɪkˈstrɔːr.dən.er.i/", "Adj."),
    ("Extreme", "ខ្លាំង", "/ɪkˈstriːm/", "Adj."), ("Eye", "ភ្នែក", "/aɪ/", "N."),
    # F
    ("Facility", "កន្លែង", "/fəˈsɪl.ə.t̬i/", "N."), ("Factor", "កត្តា", "/ˈfæk.tɚ/", "N."),
    ("Faculty", "ដេប៉ាតម៉ង់", "/ˈfæk.əl.ti/", "N."), ("Fail", "បរាជ័យ", "/feɪl/", "V."),
    ("Faith", "ជំនឿ", "/feɪθ/", "N."), ("Fame", "កិត្តិយស", "/feɪm/", "N."),
    ("Familiar", "ស្គាល់", "/fəˈmɪl.jɚ/", "Adj."), ("Fan", "អ្នកគាំទ្រ", "/fæn/", "N."),
    ("Farming", "កសិកម្ម", "/ˈfɑːr.mɪŋ/", "N."), ("Fashion", "រចនា", "/ˈfæʃ.ən/", "N."),
    ("Fate", "វាសនា", "/feɪt/", "N."), ("Favor", "ការគាំទ្រ", "/ˈfeɪ.vɚ/", "N."),
    ("Fear", "ភ័យ", "/fɪr/", "V."), ("Feature", "លក្ខណៈ", "/ˈfiː.tʃər/", "V."),
    ("Fee", "ថ្លៃ", "/fiː/", "N."), ("Fiction", "ប្រលោមលោក", "/ˈfɪk.ʃən/", "N."),
    ("Field", "វាល", "/fiːld/", "N."), ("Figure", "តួរយ៉ាង", "/ˈfɪɡ.jɚ/", "N."),
    ("File", "ឯកសារ", "/faɪl/", "N."), ("Film", "រឿង", "/fɪlm/", "N."),
    ("Final", "ចុងក្រោយ", "/ˈfaɪ.nəl/", "Adj."), ("Finding", "ការរកឃើញ", "/ˈfaɪn.dɪŋ/", "N."),
    ("Fine", "ប៉ុន្មាន", "/faɪn/", "Adj."), ("Firm", "ក្រុមហ៊ុន", "/fɝːm/", "N."),
    ("Fix", "ជួសជុល", "/fɪks/", "V."), ("Flag", "ទង់", "/flæɡ/", "N."),
    ("Floor", "ជាន់", "/flɔːr/", "N."), ("Flow", "ចរាចរ", "/floʊ/", "N."),
    ("Focus", "ផ្តោត", "/ˈfoʊ.kəs/", "V."), ("Fold", "បត់", "/foʊld/", "V."),
    ("Folk", "ប្រជាជន", "/foʊk/", "N."), ("Food supply", "ការផ្គត់ផ្គង់អាហារ", "/ˈfuːd səˌplaɪ/", "N."),
    ("For instance", "ឧទាហរណ៍", "/fɔːr ˈɪn.stəns/", "Phr."), ("Formal", "ផ្លូវការ", "/ˈfɔːr.məl/", "Adj."),
    ("Format", "ទម្រង់", "/ˈfɔːr.mæt/", "N."), ("Former", "ពីមុន", "/ˈfɔːr.mɚ/", "Adj."),
    ("Formula", "រូបមន្ត", "/ˈfɔːr.mjə.lə/", "N."), ("Forth", "ទៅមុខ", "/fɔːrθ/", "Adv."),
    ("Fortune", "ទ្រព្យ", "/ˈfɔːr.tʃən/", "N."), ("Found", "បង្កើត", "/faʊnd/", "V."),
    ("Frame", "ស៊ុម", "/freɪm/", "N."), ("Framework", "រចនាសម្ព័ន្ធ", "/ˈfreɪm.wɝːk/", "N."),
    ("Free trade", "ពាណិជ្ជកម្មសេរី", "/ˌfriː ˈtreɪd/", "N."), ("Frequency", "ប្រេកង់", "/ˈfriː.kwən.si/", "N."),
    ("Frequent", "ញឹកញាប់", "/ˈfriː.kwənt/", "Adj."), ("Fresh", "ស្រស់", "/freʃ/", "Adj."),
    ("Friendly", "រាក់ទាក់", "/ˈfrend.li/", "Adj."), ("Front", "មុខ", "/frʌnt/", "N."),
    ("Fruit", "ផ្លែឈើ", "/fruːt/", "N."), ("Fuel", "ឥន្ធនៈ", "/ˈfjuː.əl/", "N."),
    ("Full", "បរិបូរ", "/fʊl/", "Adj."), ("Function", "អនុវត្ត", "/ˈfʌŋk.ʃən/", "V."),
    ("Fund", "មូលនិធិ", "/fʌnd/", "N."), ("Fundamental", "មូលដ្ឋាន", "/ˌfʌn.dəˈmen.t̬əl/", "Adj."),
    ("Funding", "ការផ្តល់មូលនិធិ", "/ˈfʌn.dɪŋ/", "N."), ("Funeral", "ពិធីក្រាង", "/ˈfjuː.nɚ.əl/", "N."),
    ("Further", "បន្ថែម", "/ˈfɝː.ðɚ/", "Adj."), ("Future", "អនាគត", "/ˈfjuː.tʃɚ/", "N."),
    # G
    ("Gain", "ទទួល", "/ɡeɪn/", "V."), ("Gap", "គម្លាត", "/ɡæp/", "N."),
    ("Gather", "ប្រមូល", "/ˈɡæð.ɚ/", "V."), ("Gender", "ភេទ", "/ˈdʒen.dɚ/", "N."),
    ("Gene", "ហ្សែន", "/dʒiːn/", "N."), ("General", "ទូទៅ", "/ˈdʒen.ər.əl/", "Adj."),
    ("Generate", "បង្កើត", "/ˈdʒen.ə.reɪt/", "V."), ("Genetically", "តាមហ្សែន", "/dʒəˈnet.ɪ.kəl.i/", "Adv."),
    ("Genuine", "ពិត", "/ˈdʒen.ju.ɪn/", "Adj."), ("Gesture", "អាការ", "/ˈdʒes.tʃɚ/", "N."),
    ("Gift", "អំណោយ", "/ɡɪft/", "N."), ("Global", "ពិភពលោក", "/ˈɡloʊ.bəl/", "Adj."),
    ("Goal", "គោលដៅ", "/ɡoʊl/", "N."), ("Gold", "មាស", "/ɡoʊld/", "N."),
    ("Grain", "គ្រឿងចិញ្ចឹម", "/ɡreɪn/", "N."), ("Grand", "អស្ចារ្យ", "/ɡrænd/", "Adj."),
    ("Grant", "ជូន", "/ɡrænt/", "V."), ("Graph", "ក្រាហ្វ", "/ɡræf/", "N."),
    ("Grateful", "កោតក្រោយ", "/ˈɡreɪt.fəl/", "Adj."), ("Gravity", "ទម្ងន់", "/ˈɡræv.ə.t̬i/", "N."),
    ("Gray", "បៃតង", "/ɡreɪ/", "Adj."), ("Gross", "សរុប", "/ɡroʊs/", "Adj."),
    ("Guarantee", "ធានា", "/ˌɡer.ənˈtiː/", "V."), ("Guard", "ការពារ", "/ɡɑːrd/", "N."),
    ("Guest", "ភ្ញៀវ", "/ɡest/", "N."), ("Guideline", "ការណែនាំ", "/ˈɡaɪd.laɪn/", "N."),
    ("Guilty", "ខុស", "/ˈɡɪl.ti/", "Adj."), ("Gun", "កាំភ្លើង", "/ɡʌn/", "N."),
    # H
    ("Hand", "ដៃ", "/hænd/", "N."), ("Handle", "ដោះស្រាយ", "/ˈhæn.dəl/", "V."),
    ("Harm", "រងគ្រោះ", "/hɑːrm/", "N."), ("Hat", "មួក", "/hæt/", "N."),
    ("Head", "ក្បាល", "/hed/", "N."), ("Headline", "ចំណងជើង", "/ˈhed.laɪn/", "N."),
    ("Heavy", "ធ្ងន់", "/ˈhev.i/", "Adj."), ("Height", "កម្ពស់", "/haɪt/", "N."),
    ("Hence", "ដូច្នេះ", "/hens/", "Adv."), ("Highway", "ផ្លូវធំ", "/ˈhaɪ.weɪ/", "N."),
    ("Hiring", "ការជួល", "/ˈhaɪ.rɪŋ/", "N."), ("Historian", "ប្រវត្តិវិទូ", "/hɪˈstɔːr.i.ən/", "N."),
    ("Holiday", "ថ្ងៃឈប់", "/ˈhɑː.lə.deɪ/", "N."), ("Homeland", "ស្រុកកំណើត", "/ˈhoʊm.lænd/", "N."),
    ("Honest", "ស្មោះ", "/ˈɑː.nɪst/", "Adj."), ("Housing", "លំនៅដ្ឋាន", "/ˈhaʊ.zɪŋ/", "N."),
    ("Human being", "មនុស្ស", "/ˌhjuː.mən ˈbiː.ɪŋ/", "N."), ("Humorous", "រីករាយ", "/ˈhjuː.mɚ.əs/", "Adj."),
    ("Hunting", "ការប្រមាញ់", "/ˈhʌn.tɪŋ/", "N."), ("Hypothesis", "សម្មតិកម្ម", "/haɪˈpɑː.θə.sɪs/", "N."),
    # I
    ("Illegal", "ខុសច្បាប់", "/ɪˈliː.ɡəl/", "Adj."), ("Illness", "ជំងឺ", "/ˈɪl.nəs/", "N."),
    ("Image", "រូបភាព", "/ˈɪm.ɪdʒ/", "N."), ("Immediate", "ភ្លាម", "/ɪˈmiː.di.ət/", "Adj."),
    ("Immense", "ធំធន", "/ɪˈmens/", "Adj."), ("Implement", "អនុវត្ត", "/ˈɪm.plə.ment/", "V."),
    ("Imply", "បញ្ជាក់", "/ɪmˈplaɪ/", "V."), ("Import", "នាំចូល", "/ɪmˈpɔːrt/", "V."),
    ("Impose", "ដាក់", "/ɪmˈpoʊz/", "V."), ("Impressive", "បន្តិច", "/ɪmˈpres.ɪv/", "Adj."),
    ("Incident", "ព្រឹត្តិការណ៍", "/ˈɪn.sə.dənt/", "N."), ("Include", "រួមបញ្ចូល", "/ɪnˈkluːd/", "V."),
    ("Income tax", "ពន្ធចំណូល", "/ˈɪn.kʌm ˌtæks/", "N."), ("Increase", "កើន", "/ɪnˈkriːs/", "V."),
    ("Independence", "ឯករាជ្យ", "/ˌɪn.dɪˈpen.dəns/", "N."), ("Index", "លិបិក្រម", "/ˈɪn.deks/", "N."),
    ("Indicate", "បង្ហាញ", "/ˈɪn.də.keɪt/", "V."), ("Individual", "បុគ្គល", "/ˌɪn.dəˈvɪdʒ.u.əl/", "N."),
    ("Indoor", "ក្នុងផ្ទះ", "/ˌɪnˈdɔːr/", "Adj."), ("Industry", "ឧស្សាហកម្ម", "/ˈɪn.də.stri/", "N."),
    ("Inevitable", "មិនអាចជៀសវាង", "/ɪˈnev.ə.t̬ə.bəl/", "Adj."), ("Infant", "ទារក", "/ˈɪn.fənt/", "N."),
    ("Inflation", "អតិផរណា", "/ɪnˈfleɪ.ʃən/", "N."), ("Initial", "ដំបូង", "/ɪˈnɪʃ.əl/", "Adj."),
    ("Injection", "ការចាក់", "/ɪnˈdʒek.ʃən/", "N."), ("Injury", "របួស", "/ˈɪn.dʒɚ.i/", "N."),
    ("Inner", "ខាងក្នុង", "/ˈɪn.ɚ/", "Adj."), ("Input", "ការបញ្ចូល", "/ˈɪn.pʊt/", "N."),
    ("Inquiry", "ការសួរ", "/ɪnˈkwaɪr.i/", "N."), ("Insect", "សត្វល្អិត", "/ˈɪn.sekt/", "N."),
    ("Insight", "ការយល់ដឹង", "/ˈɪn.saɪt/", "N."), ("Instance", "ឧទាហរណ៍", "/ˈɪn.stəns/", "N."),
    ("Instant", "ភ្លាម", "/ˈɪn.stənt/", "Adj."), ("Instead", "ជំនួស", "/ɪnˈsted/", "Adv."),
    ("Institution", "ស្ថាប័ន", "/ˌɪn.stəˈtuː.ʃən/", "N."), ("Insurance", "ធានារ៉ាប់រង", "/ɪnˈʃʊr.əns/", "N."),
    ("Intellectual", "ខួរក្បាល", "/ˌɪn.t̬əlˈek.tʃu.əl/", "Adj."), ("Intelligence", "ពហុការណ៍", "/ɪnˈtel.ə.dʒəns/", "N."),
    ("Intend", "មានបំណង", "/ɪnˈtend/", "V."), ("Intensity", "អាំងតង់ស៊ីតេ", "/ɪnˈten.sə.t̬i/", "N."),
    ("Intent", "បំណង", "/ɪnˈtent/", "N."), ("Interaction", "អន្តរកម្ម", "/ˌɪn.tɚˈæk.ʃən/", "N."),
    ("Interest rate", "អត្រាការប្រាក់", "/ˈɪn.trəst ˌreɪt/", "N."), ("Interface", "ចំណុចប្រទាក់", "/ˈɪn.t̬ɚ.feɪs/", "N."),
    ("Internal", "ខាងក្នុង", "/ɪnˈtɝː.nəl/", "Adj."), ("International", "អន្តរជាតិ", "/ˌɪn.t̬ɚˈnæʃ.ən.əl/", "Adj."),
    ("Internet", "អន្តរប័ទ្ម", "/ˈɪn.t̬ɚ.net/", "N."), ("Interpret", "បកស្រាយ", "/ɪnˈtɝː.prɪt/", "V."),
    ("Interview", "ការសម្ភាសន៍", "/ˈɪn.t̬ɚ.vjuː/", "N."), ("Invade", "ឈ្លានពាន", "/ɪnˈveɪd/", "V."),
    ("Invasion", "ការឈ្លានពាន", "/ɪnˈveɪ.ʒən/", "N."), ("Invent", "បង្កើត", "/ɪnˈvent/", "V."),
    ("Invest", "វិនិយោគ", "/ɪnˈvest/", "V."), ("Investigator", "អ្នកស៊ើបអង្កេត", "/ɪnˈves.tə.ɡeɪ.t̬ɚ/", "N."),
    ("Invoice", "វិក័យប័ត្រ", "/ˈɪn.vɔɪs/", "N."), ("Involve", "រួមបញ្ចូល", "/ɪnˈvɑːlv/", "V."),
    ("Iron", "ដែក", "/aɪrn/", "N."), ("Island", "កោះ", "/ˈaɪ.lənd/", "N."),
    ("Issue", "បញ្ហា", "/ˈɪʃ.uː/", "N."), ("Item", "វត្ថុ", "/ˈaɪ.təm/", "N."),
    # J
    ("Joint", "រួម", "/dʒɔɪnt/", "Adj."), ("Judge", "ចៅក្រម", "/dʒʌdʒ/", "N."),
    ("Judgment", "ការវិនិច្ឆ័យ", "/ˈdʒʌdʒ.mənt/", "N."), ("Jury", "ក្រុមគណិត", "/ˈdʒʊr.i/", "N."),
    ("Justify", "ធានា", "/ˈdʒʌs.tə.faɪ/", "V."),
    # K
    ("Kill", "សម្លាប់", "/kɪl/", "V."), ("Kind", "ប្រភេទ", "/kaɪnd/", "N."),
    ("Kingdom", "ព្រះរាជាណាចក្រ", "/ˈkɪŋ.dəm/", "N."), ("Knee", "ជង្គង់", "/niː/", "N."),
    ("Knight", "អ្នកជិះសេះ", "/naɪt/", "N."),
    # L
    ("Label", "ស្លាក", "/ˈleɪ.bəl/", "N."), ("Labor union", "សហជីព", "/ˈleɪ.bɚ ˌjuː.njən/", "N."),
    ("Landmark", "ចំណុចគោល", "/ˈlænd.mɑːrk/", "N."), ("Landscape", "រូបភាព", "/ˈlænd.skeɪp/", "N."),
    ("Laptop", "កុំព្យូទ័រកែវ", "/ˈlæp.tɑːp/", "N."), ("Last", "ចុងក្រោយ", "/læst/", "Adj."),
    ("Latter", "ក្រោយ", "/ˈlæt̬.ɚ/", "Adj."), ("Launch", "បញ្ចាក់", "/lɔːntʃ/", "V."),
    ("Lawsuit", "ការប្តឹង", "/ˈlɔː.suːt/", "N."), ("Layer", "ស្រទាប់", "/ˈleɪ.ɚ/", "N."),
    ("Lead", "ដឹកនាំ", "/liːd/", "V."), ("League", "សម្ព័ន្ធ", "/liːɡ/", "N."),
    ("Leak", "រលក", "/liːk/", "V."), ("Legacy", "មរតក", "/ˈleɡ.ə.si/", "N."),
    ("Legal", "ច្បាប់", "/ˈliː.ɡəl/", "Adj."), ("Legislation", "ច្បាប់", "/ˌledʒ.ɪˈsleɪ.ʃən/", "N."),
    ("Length", "ប្រវែង", "/leŋθ/", "N."), ("Liability", "ភារកិច្ច", "/ˌlaɪ.əˈbɪl.ə.t̬i/", "N."),
    ("Liberal", "សេរី", "/ˈlɪb.ɚ.əl/", "Adj."), ("License", "អាជ្ញាប័ណ្ណ", "/ˈlaɪ.səns/", "N."),
    ("Lifetime", "ជីវិត", "/ˈlaɪf.taɪm/", "N."), ("Likely", "អាច", "/ˈlaɪ.kli/", "Adj."),
    ("Limit", "ដែន", "/ˈlɪm.ɪt/", "N."), ("Link", "តភ្ជាប់", "/lɪŋk/", "V."),
    ("Liquid", "រាវ", "/ˈlɪk.wɪd/", "N."), ("Listing", "ការរាយ", "/ˈlɪs.tɪŋ/", "N."),
    ("Literacy", "អក្សរសាស្ត្រ", "/ˈlɪt̬.ɚ.ə.si/", "N."), ("Literary", "អក្សរសាស្ត្រ", "/ˈlɪt̬.ə.rer.i/", "Adj."),
    ("Load", "ផ្ទុក", "/loʊd/", "V."), ("Loan", "កម្ចី", "/loʊn/", "N."),
    ("Locate", "តំណាង", "/ˈloʊ.keɪt/", "V."), ("Location", "ទីតាំង", "/loʊˈkeɪ.ʃən/", "N."),
    ("Logic", "តក្កវិទ្យា", "/ˈlɑː.dʒɪk/", "N."), ("Logo", "ឡូហ្គោ", "/ˈloʊ.ɡoʊ/", "N."),
    ("Long-term", "វែង", "/ˌlɔːŋˈtɝːm/", "Adj."), ("Lung", "ស្លាប", "/lʌŋ/", "N."),
    # M
    ("Machine", "ម៉ាស៊ីន", "/məˈʃiːn/", "N."), ("Magazine", "ទស្សនាវដ្តី", "/ˌmæɡ.əˈziːn/", "N."),
    ("Magnitude", "ទំហំ", "/ˈmæɡ.nə.tuːd/", "N."), ("Maintain", "រក្សា", "/meɪnˈteɪn/", "V."),
    ("Major", "ធំ", "/ˈmeɪ.dʒɚ/", "Adj."), ("Majority", "ភាគច្រើន", "/məˈdʒɔːr.ə.t̬i/", "N."),
    ("Male", "ប្រុស", "/meɪl/", "Adj."), ("Manner", "របៀប", "/ˈmæn.ɚ/", "N."),
    ("Manufacture", "ផលិត", "/ˌmæn.jəˈfæk.tʃɚ/", "V."), ("Manufacturing", "ផលិតកម្ម", "/ˌmæn.jəˈfæk.tʃɚ.ɪŋ/", "N."),
    ("Margin", "រឹម", "/ˈmɑːr.dʒɪn/", "N."), ("Marine", "សមុទ្រ", "/məˈriːn/", "Adj."),
    ("Marketing", "ទីផ្សារ", "/ˈmɑːr.kɪ.tɪŋ/", "N."), ("Marriage", "អាពាហ៍ពិពាហ៍", "/ˈmer.ɪdʒ/", "N."),
    ("Mass", "ម៉ាស", "/mæs/", "N."), ("Master", "បង្រៀន", "/ˈmæs.tɚ/", "V."),
    ("Match", "ផ្គូផ្គង", "/mætʃ/", "V."), ("Material", "សម្ភារៈ", "/məˈtɪr.i.əl/", "N."),
    ("Mathematical", "គណិត", "/ˌmæθ.əˈmæt̬.ɪ.kəl/", "Adj."), ("Matter", "រឿង", "/ˈmæt̬.ɚ/", "N."),
    ("Mature", "ពេញវ័យ", "/məˈtʃʊr/", "Adj."), ("Maximum", "អតិបរមា", "/ˈmæk.sə.məm/", "N."),
    ("Meaning", "អត្ថន័យ", "/ˈmiː.nɪŋ/", "N."), ("Mean", "មានន័យ", "/miːn/", "V."),
    ("Measure", "វាស់", "/ˈmeʒ.ɚ/", "V."), ("Mechanism", "យន្តការ", "/ˈmek.ə.nɪ.zəm/", "N."),
    ("Media", "មេឌៀ", "/ˈmiː.di.ə/", "N."), ("Medical", "វេជ្ជសាស្ត្រ", "/ˈmed.ɪ.kəl/", "Adj."),
    ("Medicare", "ធានារ៉ាប់រងសុខភាព", "/ˈmed.ɪ.ker/", "N."), ("Medium", "មជ្ឈមណ្ឌល", "/ˈmiː.di.əm/", "N."),
    ("Mental", "ផ្លូវចិត្ត", "/ˈmen.t̬əl/", "Adj."), ("Mercy", "ការអាណិត", "/ˈmɝː.si/", "N."),
    ("Merge", "បញ្ចូល", "/mɝːdʒ/", "V."), ("Method", "វិធី", "/ˈmeθ.əd/", "N."),
    ("Migration", "ការធ្វើអន្តោប្រវេសន៍", "/maɪˈɡreɪ.ʃən/", "N."), ("Million", "លាន", "/ˈmɪl.jən/", "N."),
    ("Minimum", "អប្បបរមា", "/ˈmɪn.ə.məm/", "N."), ("Ministry", "ក្រសួង", "/ˈmɪn.ə.stri/", "N."),
    ("Minor", "តូច", "/ˈmaɪ.nɚ/", "Adj."), ("Minute", "នាទី", "/ˈmɪn.ət/", "N."),
    ("Mirror", "កញ្ចក់", "/ˈmɪr.ɚ/", "N."), ("Missile", "រ៉ាកេត", "/ˈmɪs.əl/", "N."),
    ("Missing", "បាត់", "/ˈmɪs.ɪŋ/", "Adj."), ("Mission", "បេសកកម្ម", "/ˈmɪʃ.ən/", "N."),
    ("Mix", "លាយ", "/mɪks/", "V."), ("Mobile", "ចល័ត", "/ˈmoʊ.bəl/", "Adj."),
    ("Mode", "របៀប", "/moʊd/", "N."), ("Model", "គំរូ", "/ˈmɑː.dəl/", "N."),
    ("Moderate", "មធ្យម", "/ˈmɑː.dɚ.ət/", "Adj."), ("Modern", "ទំនើប", "/ˈmɑː.dɚn/", "Adj."),
    ("Modify", "កែប្រែ", "/ˈmɑː.də.faɪ/", "V."), ("Module", "ម៉ូឌុល", "/ˈmɑː.dʒuːl/", "N."),
    ("Molecule", "ម៉ូលេកុល", "/ˈmɑː.lɪ.kjuːl/", "N."), ("Monitor", "តាមដាន", "/ˈmɑː.nə.t̬ɚ/", "V."),
    ("Moral", "សីលធម៌", "/ˈmɔːr.əl/", "Adj."), ("Motion", "ចលនា", "/ˈmoʊ.ʃən/", "N."),
    ("Motor", "ម៉ូទ័រ", "/ˈmoʊ.t̬ɚ/", "N."), ("Mountain", "ភ្នំ", "/ˈmaʊn.tən/", "N."),
    ("Mouse", "កណ្ដុរ", "/maʊs/", "N."), ("Movement", "ចលនា", "/ˈmuːv.mənt/", "N."),
    ("Movie", "រឿង", "/ˈmuː.vi/", "N."), ("Multiple", "ច្រើន", "/ˈmʌl.tə.pəl/", "Adj."),
    ("Muscle", "សាច់ដុំ", "/ˈmʌs.əl/", "N."), ("Museum", "វិចិត្រសិល្បៈ", "/mjuːˈziː.əm/", "N."),
    ("Myth", "ទេវកថា", "/mɪθ/", "N."),
    # N
    ("Narrative", "រឿង", "/ˈner.ə.t̬ɪv/", "N."), ("Nation", "ប្រទេស", "/ˈneɪ.ʃən/", "N."),
    ("Native", "កំណើត", "/ˈneɪ.t̬ɪv/", "Adj."), ("Navy", "កងទ័ពជើងទឹក", "/ˈneɪ.vi/", "N."),
    ("Necessary", "ចាំបាច់", "/ˈnes.ə.ser.i/", "Adj."), ("Neglect", "ធេះ", "/nɪˈɡlekt/", "V."),
    ("Negotiate", "ចរចា", "/nɪˈɡoʊ.ʃi.eɪt/", "V."), ("Neighbor", "ជិតខាង", "/ˈneɪ.bɚ/", "N."),
    ("Network", "បណ្តាញ", "/ˈnet.wɝːk/", "N."), ("Neutral", "អព្យាក្រឹត", "/ˈnuː.trəl/", "Adj."),
    ("Never", "មិនដែល", "/ˈnev.ɚ/", "Adv."), ("Night", "យប់", "/naɪt/", "N."),
    ("Noise", "សម្លេង", "/nɔɪz/", "N."), ("Nonprofit", "មិនប្រាក់", "/ˌnɑːnˈprɑː.fɪt/", "Adj."),
    ("Normal", "ធម្មតា", "/ˈnɔːr.məl/", "Adj."), ("Nose", "ច្រមុះ", "/noʊz/", "N."),
    ("Nuclear", "នុយក្លេអ៊ែរ", "/ˈnuː.kli.ɚ/", "Adj."), ("Null", "ទទេ", "/nʌl/", "Adj."),
]

def load_existing():
    """Load existing entries from file."""
    entries = []
    header_lines = []
    with open(VOCAB_FILE, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or "【" in line or line.startswith("─") or line.startswith("Word\t"):
                continue
            if "\t" in line:
                parts = line.split("\t", 3)
                if len(parts) >= 3:
                    w, k, ipa = parts[0].strip(), parts[1].strip(), parts[2].strip()
                    t = parts[3].strip() if len(parts) >= 4 else "N."
                    if w:
                        entries.append((w, k, ipa, t))
    return entries

def main():
    existing = load_existing()
    existing_lower = {e[0].lower(): e for e in existing}
    added = 0
    for w, k, ipa, t in NEW:
        if w.lower() not in existing_lower:
            existing_lower[w.lower()] = (w, k, ipa, t)
            added += 1
    # Sort: group by first letter, then alphabetically
    def key_func(e):
        first = e[0][0].upper() if e[0] else " "
        return (first, e[0].lower())
    all_entries = sorted(existing_lower.values(), key=key_func)
    # Build output with section headers
    sections = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    out = [
        "Promissed land VOCABULARY",
        "English – Khmer – IPA – Part of speech (N. / V. / Adj. / Adv. / Phr.)",
        "",
        "Word\tKhmer\tIPA\tPart of speech",
        "─" * 60,
        "",
    ]
    for s in sections:
        section_entries = [e for e in all_entries if e[0] and e[0][0].upper() == s]
        if section_entries:
            out.append(f"  【 {s} 】")
            for w, k, ipa, t in sorted(section_entries, key=lambda x: x[0].lower()):
                out.append(f"{w}\t{k}\t{ipa}\t{t}")
            out.append("")
    with open(VOCAB_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"Added {added} new entries. Total: {len(all_entries)}")

if __name__ == "__main__":
    main()
