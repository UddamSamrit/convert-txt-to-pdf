#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Expand Secrets-of-the-Millionaire-Mind.txt to 1000 entries (1-word and 2-word only).
Run: python scripts/expand_secrets_to_1000.py"""
import os
import unicodedata

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETS_FILE = os.path.join(SCRIPT_DIR, "data", "Secrets-of-the-Millionaire-Mind.txt")
PROMISSED_FILE = os.path.join(SCRIPT_DIR, "data", "Promissed-Land.txt")
TARGET = 1000

# Supplemental entries (1-2 words) to reach 1000 - wealth/mindset/business vocabulary
SUPPLEMENT = [
    ("Admire", "គោរព", "/ədˈmaɪr/", "V."), ("Adopt", "ទទួលយក", "/əˈdɑːpt/", "V."),
    ("Adventure", "ការផ្សងព្រេង", "/ədˈven.tʃər/", "N."), ("Allow", "អនុញ្ញាត", "/əˈlaʊ/", "V."),
    ("Amaze", "គួរឱ្យភ្ញាក់ផ្អើល", "/əˈmeɪz/", "V."), ("Apply", "អនុវត្ត", "/əˈplaɪ/", "V."),
    ("Approve", "អនុម័ត", "/əˈpruːv/", "V."), ("Assert", "បញ្ជាក់", "/əˈsɝːt/", "V."),
    ("Assign", "ចាត់តាំង", "/əˈsaɪn/", "V."), ("Assume", "សន្មត", "/əˈsuːm/", "V."),
    ("Avoid", "ជៀសវាង", "/əˈvɔɪd/", "V."), ("Backup", "ជំនួស", "/ˈbæk.ʌp/", "N."),
    ("Bargain", "ជួញដូរ", "/ˈbɑːr.ɡən/", "N."), ("Behave", "ប្រព្រឹត្ត", "/bɪˈheɪv/", "V."),
    ("Believe", "ជឿ", "/bɪˈliːv/", "V."), ("Belong", "ជាកម្មសិទ្ធិ", "/bɪˈlɔːŋ/", "V."),
    ("Borrow", "ខ្ចី", "/ˈbɑːr.oʊ/", "V."), ("Brand", "ម៉ាក", "/brænd/", "N."),
    ("Breakthrough", "ការរកឃើញ", "/ˈbreɪk.θruː/", "N."), ("Brief", "សង្ខេប", "/briːf/", "Adj."),
    ("Bright", "ភ្លឺ", "/braɪt/", "Adj."), ("Build", "សាងសង់", "/bɪld/", "V."),
    ("Buyer", "អ្នកទិញ", "/ˈbaɪ.ɚ/", "N."), ("Calculate", "គណនា", "/ˈkæl.kjə.leɪt/", "V."),
    ("Cancel", "លុបចោល", "/ˈkæn.səl/", "V."), ("Capable", "មានសមត្ថភាព", "/ˈkeɪ.pə.bəl/", "Adj."),
    ("Cash", "ប្រាក់សាច់", "/kæʃ/", "N."), ("Celebrate", "ប្រារព្ធ", "/ˈsel.ə.breɪt/", "V."),
    ("Chance", "ឱកាស", "/tʃæns/", "N."), ("Change", "ផ្លាស់ប្តូរ", "/tʃeɪndʒ/", "V."),
    ("Channel", "ឆានែល", "/ˈtʃæn.əl/", "N."), ("Charity", "សប្បុរសធម៌", "/ˈtʃer.ə.ti/", "N."),
    ("Cheap", "ថោក", "/tʃiːp/", "Adj."), ("Check", "ពិនិត្យ", "/tʃek/", "V."),
    ("Clear", "ច្បាស់", "/klɪr/", "Adj."), ("Client", "អតិថិជន", "/ˈklaɪ.ənt/", "N."),
    ("Collect", "ប្រមូល", "/kəˈlekt/", "V."), ("Combine", "រួមបញ្ចូល", "/kəmˈbaɪn/", "V."),
    ("Comfort zone", "តំបន់គិលានុភាព", "/ˈkʌm.fɚ ˌzoʊn/", "N."),
    ("Compare", "ធៀប", "/kəmˈper/", "V."), ("Complain", "ចោទប្រកាន់", "/kəmˈpleɪn/", "V."),
    ("Complete", "បញ្ចប់", "/kəmˈpliːt/", "V."), ("Complex", "ស្មុគស្មាញ", "/kəmˈpleks/", "Adj."),
    ("Complicate", "ស្មុគស្មាញ", "/ˈkɑːm.plɪ.keɪt/", "V."), ("Concentrate", "ផ្តោត", "/ˈkɑːn.sən.treɪt/", "V."),
    ("Concern", "ការព្រួយបារម្ភ", "/kənˈsɝːn/", "N."), ("Conduct", "អនុវត្ត", "/kənˈdʌkt/", "V."),
    ("Confer", "ផ្តល់", "/kənˈfɝː/", "V."), ("Connect", "តភ្ជាប់", "/kəˈnekt/", "V."),
    ("Consider", "ពិចារណា", "/kənˈsɪd.ɚ/", "V."), ("Consistent", "ស៊ីសង្វាក់", "/kənˈsɪs.tənt/", "Adj."),
    ("Consume", "ប្រើប្រាស់", "/kənˈsuːm/", "V."), ("Contact", "ទំនាក់ទំនង", "/ˈkɑːn.tækt/", "N."),
    ("Content", "មាតិកា", "/ˈkɑːn.tent/", "N."), ("Continue", "បន្ត", "/kənˈtɪn.juː/", "V."),
    ("Contract", "កិច្ចសន្យា", "/ˈkɑːn.trækt/", "N."), ("Convince", "ធ្វើឱ្យជឿ", "/kənˈvɪns/", "V."),
    ("Copy", "ចម្លង", "/ˈkɑː.pi/", "V."), ("Corporation", "ក្រុមហ៊ុន", "/ˌkɔːr.pəˈreɪ.ʃən/", "N."),
    ("Correct", "ត្រឹមត្រូវ", "/kəˈrekt/", "Adj."), ("Cost", "តម្លៃ", "/kɔːst/", "N."),
    ("Count", "រាប់", "/kaʊnt/", "V."), ("Counter", "ប្រឆាំង", "/ˈkaʊn.tɚ/", "V."),
    ("Create", "បង្កើត", "/kriˈeɪt/", "V."), ("Credit", "ឥណទាន", "/ˈkred.ɪt/", "N."),
    ("Crisis", "វិបត្តិ", "/ˈkraɪ.sɪs/", "N."), ("Critical", "សំខាន់", "/ˈkrɪt̬.ɪ.kəl/", "Adj."),
    ("Criticize", "រិះគន់", "/ˈkrɪt̬.ə.saɪz/", "V."), ("Culture", "វប្បធម៌", "/ˈkʌl.tʃər/", "N."),
    ("Current", "បច្ចុប្បន្ន", "/ˈkɝː.ənt/", "Adj."), ("Custom", "ទម្លាប់", "/ˈkʌs.təm/", "N."),
    ("Damage", "រងគ្រោះ", "/ˈdæm.ɪdʒ/", "N."), ("Daring", "ក្លាហាន", "/ˈder.ɪŋ/", "Adj."),
    ("Data", "ទិន្នន័យ", "/ˈdeɪ.tə/", "N."), ("Deal", "កិច្ចព្រមព្រៀង", "/diːl/", "N."),
    ("Decade", "សតវត្ស", "/ˈdek.eɪd/", "N."), ("Decline", "ធ្លាក់", "/dɪˈklaɪn/", "V."),
    ("Define", "កំណត់", "/dɪˈfaɪn/", "V."), ("Delay", "ពន្យារ", "/dɪˈleɪ/", "V."),
    ("Deliver", "ដឹកជញ្ជូន", "/dɪˈlɪv.ɚ/", "V."), ("Demand", "តម្រូវការ", "/dɪˈmænd/", "N."),
    ("Deny", "បដិសេធ", "/dɪˈnaɪ/", "V."), ("Depend", "ពឹងផ្អែក", "/dɪˈpend/", "V."),
    ("Describe", "ពិពណ៌នា", "/dɪˈskraɪb/", "V."), ("Design", "រចនា", "/dɪˈzaɪn/", "N."),
    ("Detect", "រកឃើញ", "/dɪˈtekt/", "V."), ("Develop", "អភិវឌ្ឍ", "/dɪˈvel.əp/", "V."),
    ("Differ", "ខុសគ្នា", "/ˈdɪf.ɚ/", "V."), ("Direct", "ផ្ទាល់", "/dəˈrekt/", "Adj."),
    ("Discuss", "ពិភាក្សា", "/dɪˈskʌs/", "V."), ("Dismiss", "បណ្តេញ", "/dɪsˈmɪs/", "V."),
    ("Display", "បង្ហាញ", "/dɪˈspleɪ/", "V."), ("Divide", "ចែក", "/dɪˈvaɪd/", "V."),
    ("Double", "ទ្វេ", "/ˈdʌb.əl/", "Adj."), ("Doubt", "រង្គាល", "/daʊt/", "N."),
    ("Dramatic", "រឿងភាគយន្ត", "/drəˈmæt̬.ɪk/", "Adj."), ("Draw", "គូរ", "/drɔː/", "V."),
    ("Dream", "សុបិន", "/driːm/", "N."), ("Drive", "បើក", "/draɪv/", "V."),
    ("Due", "ដល់ពេល", "/duː/", "Adj."), ("Duplicate", "ចម្លង", "/ˈduː.plə.keɪt/", "V."),
    ("Duration", "រយៈពេល", "/djʊˈreɪ.ʃən/", "N."), ("Duty", "កាតព្វកិច្ច", "/ˈduː.t̬i/", "N."),
    ("Eager", "ចេញចិត្ត", "/ˈiː.ɡɚ/", "Adj."), ("Earn", "រកលុយ", "/ɝːn/", "V."),
    ("Echo", "គ្រាប់", "/ˈek.oʊ/", "N."), ("Edit", "កែសម្រួល", "/ˈed.ɪt/", "V."),
    ("Effective", "មានប្រសិទ្ធភាព", "/ɪˈfek.tɪv/", "Adj."), ("Element", "ធាតុ", "/ˈel.ə.mənt/", "N."),
    ("Eliminate", "លុប", "/ɪˈlɪm.ə.neɪt/", "V."), ("Emphasize", "ពន្យល់", "/ˈem.fə.saɪz/", "V."),
    ("Enable", "អនុញ្ញាត", "/ɪˈneɪ.bəl/", "V."), ("Encourage", "លើកទឹកចិត្ត", "/ɪnˈkɝː.ɪdʒ/", "V."),
    ("Energy", "ថាមពល", "/ˈen.ɚ.dʒi/", "N."), ("Engage", "ចូលរួម", "/ɪnˈɡeɪdʒ/", "V."),
    ("Engine", "ម៉ាស៊ីន", "/ˈen.dʒɪn/", "N."), ("Enhance", "កែលម្អ", "/ɪnˈhæns/", "V."),
    ("Enough", "គ្រប់គ្រាន់", "/ɪˈnʌf/", "Adj."), ("Ensure", "ធានា", "/ɪnˈʃʊr/", "V."),
    ("Enter", "ចូល", "/ˈen.tɚ/", "V."), ("Entertain", "លេង", "/ˌen.t̬ɚˈteɪn/", "V."),
    ("Enthusiasm", "ចេញចិត្ត", "/ɪnˈθuː.zi.æz.əm/", "N."), ("Environment", "បរិស្ថាន", "/ɪnˈvaɪ.rən.mənt/", "N."),
    ("Equal", "ស្មើ", "/ˈiː.kwəl/", "Adj."), ("Equipment", "ឧបករណ៍", "/ɪˈkwɪp.mənt/", "N."),
    ("Escape", "ភាយ", "/ɪˈskeɪp/", "V."), ("Essay", "អត្ថបទ", "/ˈes.eɪ/", "N."),
    ("Essential", "ចាំបាច់", "/ɪˈsen.ʃəl/", "Adj."), ("Establish", "បង្កើត", "/ɪˈstæb.lɪʃ/", "V."),
    ("Estimate", "ប៉ាន់ស្មាន", "/ˈes.tə.meɪt/", "V."), ("Ethic", "សីលធម៌", "/ˈeθ.ɪk/", "N."),
    ("Evaluate", "វាយតម្លៃ", "/ɪˈvæl.ju.eɪt/", "V."), ("Event", "ព្រឹត្តិការណ៍", "/ɪˈvent/", "N."),
    ("Evidence", "ភស្តុតាង", "/ˈev.ɪ.dəns/", "N."), ("Exact", "ពិតប្រាកដ", "/ɪɡˈzækt/", "Adj."),
    ("Examine", "ពិនិត្យ", "/ɪɡˈzæm.ɪn/", "V."), ("Example", "ឧទាហរណ៍", "/ɪɡˈzæm.pəl/", "N."),
    ("Exchange", "ផ្លាស់ប្តូរ", "/ɪksˈtʃeɪndʒ/", "V."), ("Exclude", "ដកចេញ", "/ɪkˈskluːd/", "V."),
    ("Execute", "ប្រតិបត្តិ", "/ˈek.sɪ.kjuːt/", "V."), ("Exercise", "លំហាត់ប្រាណ", "/ˈek.sɚ.saɪz/", "N."),
    ("Expand", "ពង្រីក", "/ɪkˈspænd/", "V."), ("Expect", "រំពឹង", "/ɪkˈspekt/", "V."),
    ("Expense", "ចំណាយ", "/ɪkˈspens/", "N."), ("Expert", "អ្នកជំនាញ", "/ˈek.spɝːt/", "N."),
    ("Explain", "ពន្យល់", "/ɪkˈspleɪn/", "V."), ("Express", "បង្ហាញ", "/ɪkˈspres/", "V."),
    ("Extend", "បន្ថែម", "/ɪkˈstend/", "V."), ("Extra", "បន្ថែម", "/ˈek.strə/", "Adj."),
    ("Face", "មុខ", "/feɪs/", "N."), ("Factor", "កត្តា", "/ˈfæk.tɚ/", "N."),
    ("Fail", "បរាជ័យ", "/feɪl/", "V."), ("Fair", "សមធម៌", "/fer/", "Adj."),
    ("Faith", "ជំនឿ", "/feɪθ/", "N."), ("Fame", "កិត្តិយស", "/feɪm/", "N."),
    ("Familiar", "ស្គាល់", "/fəˈmɪl.jɚ/", "Adj."), ("Favorite", "ចូលចិត្ត", "/ˈfeɪ.vər.ət/", "Adj."),
    ("Fee", "ថ្លៃ", "/fiː/", "N."), ("Feedback", "មតិយោបល់", "/ˈfiːd.bæk/", "N."),
    ("Fill", "បំពេញ", "/fɪl/", "V."), ("Final", "ចុងក្រោយ", "/ˈfaɪ.nəl/", "Adj."),
    ("Finance", "ហិរញ្ញវត្ថុ", "/ˈfaɪ.næns/", "N."), ("Finding", "ការរកឃើញ", "/ˈfaɪn.dɪŋ/", "N."),
    ("Fix", "ជួសជុល", "/fɪks/", "V."), ("Focus", "ផ្តោត", "/ˈfoʊ.kəs/", "V."),
    ("Force", "កម្លាំង", "/fɔːrs/", "N."), ("Forget", "ភ្លេច", "/fɚˈɡet/", "V."),
    ("Form", "ទម្រង់", "/fɔːrm/", "N."), ("Fortunate", "គាត់សំណាង", "/ˈfɔːr.tʃə.nət/", "Adj."),
    ("Frame", "ស៊ុម", "/freɪm/", "N."), ("Free", "ឥតគិតថ្លៃ", "/friː/", "Adj."),
    ("Fresh", "ស្រស់", "/freʃ/", "Adj."), ("Friend", "មិត្ត", "/frend/", "N."),
    ("Full", "បរិបូរ", "/fʊl/", "Adj."), ("Function", "អនុវត្ត", "/ˈfʌŋk.ʃən/", "V."),
    ("Fund", "មូលនិធិ", "/fʌnd/", "N."), ("Future", "អនាគត", "/ˈfjuː.tʃɚ/", "N."),
    ("Gain", "ទទួល", "/ɡeɪn/", "V."), ("Gap", "គម្លាត", "/ɡæp/", "N."),
    ("Gather", "ប្រមូល", "/ˈɡæð.ɚ/", "V."), ("General", "ទូទៅ", "/ˈdʒen.ər.əl/", "Adj."),
    ("Generate", "បង្កើត", "/ˈdʒen.ə.reɪt/", "V."), ("Genuine", "ពិត", "/ˈdʒen.ju.ɪn/", "Adj."),
    ("Gift", "អំណោយ", "/ɡɪft/", "N."), ("Goal", "គោលដៅ", "/ɡoʊl/", "N."),
    ("Gradual", "ប៉ុន្មានជំហាន", "/ˈɡrædʒ.u.əl/", "Adj."), ("Grand", "អស្ចារ្យ", "/ɡrænd/", "Adj."),
    ("Grant", "ជូន", "/ɡrænt/", "V."), ("Grateful", "កោតក្រោយ", "/ˈɡreɪt.fəl/", "Adj."),
    ("Greed", "ភាពលោភ", "/ɡriːd/", "N."), ("Grow", "រីកចម្រើន", "/ɡroʊ/", "V."),
    ("Guard", "ការពារ", "/ɡɑːrd/", "N."), ("Guess", "ទស្សន៍ទាយ", "/ɡes/", "V."),
    ("Guide", "ណែនាំ", "/ɡaɪd/", "N."), ("Guilty", "ខុស", "/ˈɡɪl.ti/", "Adj."),
    ("Habit", "ទម្លាប់", "/ˈhæb.ɪt/", "N."), ("Handle", "ដោះស្រាយ", "/ˈhæn.dəl/", "V."),
    ("Harm", "រងគ្រោះ", "/hɑːrm/", "N."), ("Harmony", "ភាពពុទ្ធា", "/ˈhɑːr.mə.ni/", "N."),
    ("Honest", "ស្មោះ", "/ˈɑː.nɪst/", "Adj."), ("Honor", "កិត្តិយស", "/ˈɑː.nɚ/", "N."),
    ("Hope", "ក្តីសង្ឃឹម", "/hoʊp/", "N."), ("Huge", "ធំធន", "/hjuːdʒ/", "Adj."),
    ("Humorous", "រីករាយ", "/ˈhjuː.mɚ.əs/", "Adj."), ("Idea", "គំនិត", "/aɪˈdiː.ə/", "N."),
    ("Identify", "កំណត់", "/aɪˈden.tə.faɪ/", "V."), ("Ignore", "មិនអើពើ", "/ɪɡˈnɔːr/", "V."),
    ("Immediate", "ភ្លាម", "/ɪˈmiː.di.ət/", "Adj."), ("Impact", "ផលប៉ះពាល់", "/ˈɪm.pækt/", "N."),
    ("Improve", "កែលម្អ", "/ɪmˈpruːv/", "V."), ("Include", "រួមបញ្ចូល", "/ɪnˈkluːd/", "V."),
    ("Income", "ចំណូល", "/ˈɪn.kʌm/", "N."), ("Increase", "កើន", "/ɪnˈkriːs/", "V."),
    ("Independent", "ឯករាជ្យ", "/ˌɪn.dɪˈpen.dənt/", "Adj."), ("Indicator", "សញ្ញា", "/ˈɪn.də.keɪ.t̬ɚ/", "N."),
    ("Individual", "បុគ្គល", "/ˌɪn.dəˈvɪdʒ.u.əl/", "N."), ("Influence", "ឥទ្ធិពល", "/ˈɪn.flu.əns/", "N."),
    ("Inform", "ជូនដំណឹង", "/ɪnˈfɔːrm/", "V."), ("Initial", "ដំបូង", "/ɪˈnɪʃ.əl/", "Adj."),
    ("Innovation", "នវានុវត្តន៍", "/ˌɪn.əˈveɪ.ʃən/", "N."), ("Input", "ការបញ្ចូល", "/ˈɪn.pʊt/", "N."),
    ("Inspect", "ពិនិត្យ", "/ɪnˈspekt/", "V."), ("Instance", "ឧទាហរណ៍", "/ˈɪn.stəns/", "N."),
    ("Instead", "ជំនួស", "/ɪnˈsted/", "Adv."), ("Integrity", "សុចរិតភាព", "/ɪnˈteɡ.rə.ti/", "N."),
    ("Intelligence", "ពហុការណ៍", "/ɪnˈtel.ə.dʒəns/", "N."), ("Intend", "មានបំណង", "/ɪnˈtend/", "V."),
    ("Intent", "បំណង", "/ɪnˈtent/", "N."), ("Interest", "ការប្រាក់", "/ˈɪn.trəst/", "N."),
    ("Internal", "ខាងក្នុង", "/ɪnˈtɝː.nəl/", "Adj."), ("Interpret", "បកស្រាយ", "/ɪnˈtɝː.prɪt/", "V."),
    ("Interview", "ការសម្ភាសន៍", "/ˈɪn.t̬ɚ.vjuː/", "N."), ("Introduce", "ណែនាំ", "/ˌɪn.trəˈduːs/", "V."),
    ("Invent", "បង្កើត", "/ɪnˈvent/", "V."), ("Investigate", "ស៊ើបអង្កេត", "/ɪnˈves.tə.ɡeɪt/", "V."),
    ("Invite", "អញ្ជើញ", "/ɪnˈvaɪt/", "V."), ("Involve", "រួមបញ្ចូល", "/ɪnˈvɑːlv/", "V."),
    ("Issue", "បញ្ហា", "/ˈɪʃ.uː/", "N."), ("Item", "វត្ថុ", "/ˈaɪ.təm/", "N."),
    ("Job", "ការងារ", "/dʒɑːb/", "N."), ("Join", "ចូលរួម", "/dʒɔɪn/", "V."),
    ("Joint", "រួម", "/dʒɔɪnt/", "Adj."), ("Judge", "ចៅក្រម", "/dʒʌdʒ/", "N."),
    ("Jump", "ច្រៀក", "/dʒʌmp/", "V."), ("Key", "សោ", "/kiː/", "N."),
    ("Kill", "សម្លាប់", "/kɪl/", "V."), ("Kind", "ប្រភេទ", "/kaɪnd/", "N."),
    ("Knowledge", "ចំណេះដឹង", "/ˈnɑː.lɪdʒ/", "N."), ("Label", "ស្លាក", "/ˈleɪ.bəl/", "N."),
    ("Lack", "ខ្វះខាត", "/læk/", "N."), ("Land", "ដី", "/lænd/", "N."),
    ("Large", "ធំ", "/lɑːrdʒ/", "Adj."), ("Last", "ចុងក្រោយ", "/læst/", "Adj."),
    ("Laugh", "សើច", "/læf/", "V."), ("Launch", "បញ្ចាក់", "/lɔːntʃ/", "V."),
    ("Law", "ច្បាប់", "/lɔː/", "N."), ("Lead", "ដឹកនាំ", "/liːd/", "V."),
    ("Leader", "អ្នកដឹកនាំ", "/ˈliː.dɚ/", "N."), ("Learn", "រៀន", "/lɝːn/", "V."),
    ("Leave", "ចាកចេញ", "/liːv/", "V."), ("Legal", "ច្បាប់", "/ˈliː.ɡəl/", "Adj."),
    ("Lend", "ឲ្យខ្ចី", "/lend/", "V."), ("Length", "ប្រវែង", "/leŋθ/", "N."),
    ("Level", "កម្រិត", "/ˈlev.əl/", "N."), ("Liable", "ទទួលខុសត្រូវ", "/ˈlaɪ.ə.bəl/", "Adj."),
    ("Liberal", "សេរី", "/ˈlɪb.ɚ.əl/", "Adj."), ("License", "អាជ្ញាប័ណ្ណ", "/ˈlaɪ.səns/", "N."),
    ("Lifestyle", "របៀបរស់នៅ", "/ˈlaɪf.staɪl/", "N."), ("Lifetime", "ជីវិត", "/ˈlaɪf.taɪm/", "N."),
    ("Likely", "អាច", "/ˈlaɪ.kli/", "Adj."), ("Limit", "ដែន", "/ˈlɪm.ɪt/", "N."),
    ("Link", "តភ្ជាប់", "/lɪŋk/", "V."), ("List", "បញ្ជី", "/lɪst/", "N."),
    ("Listen", "ស្តាប់", "/ˈlɪs.ən/", "V."), ("Live", "រស់", "/lɪv/", "V."),
    ("Loan", "កម្ចី", "/loʊn/", "N."), ("Local", "ក្នុងតំបន់", "/ˈloʊ.kəl/", "Adj."),
    ("Locate", "តំណាង", "/ˈloʊ.keɪt/", "V."), ("Lock", "ចាក់សោ", "/lɑːk/", "V."),
    ("Logic", "តក្កវិជ្ជា", "/ˈlɑː.dʒɪk/", "N."), ("Long", "វែង", "/lɔːŋ/", "Adj."),
    ("Look", "មើល", "/lʊk/", "V."), ("Loss", "ការបាត់បង់", "/lɔːs/", "N."),
    ("Love", "សេចក្តីស្រឡាញ់", "/lʌv/", "N."), ("Loyalty", "ភាពស្មោះត្រង់", "/ˈlɔɪ.əl.ti/", "N."),
    ("Luck", "សំណាង", "/lʌk/", "N."), ("Lucky", "សំណាងល្អ", "/ˈlʌk.i/", "Adj."),
]


def word_count(s):
    """Count words; entry must be 1 or 2 words."""
    return len((s or "").strip().split())


def load_entries(path, max_words=2):
    """Load vocab entries: (word, khmer, ipa, wtype). Filter to 1-2 word entries."""
    entries = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or "【" in line or line.startswith("─") or line.startswith("Word\t"):
                continue
            if "READING COMPREHENSION" in line or line.startswith("══") or line.startswith("Q") and "\t" in line:
                break
            if "\t" in line:
                parts = line.split("\t", 3)
                if len(parts) >= 3:
                    w = parts[0].strip()
                    k = unicodedata.normalize("NFC", parts[1].strip())
                    ipa = parts[2].strip()
                    t = parts[3].strip() if len(parts) >= 4 else "N."
                    if w and word_count(w) <= max_words:
                        entries.append((w, k, ipa, t))
    return entries


def load_quiz(path):
    """Load Q&A section."""
    lines = []
    in_quiz = False
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            if "READING COMPREHENSION" in line:
                in_quiz = True
            if in_quiz:
                lines.append(line.rstrip("\n"))
    return "\n".join(lines)


def main():
    # 1. Load Secrets entries (book-specific) - prioritize these
    secrets = load_entries(SECRETS_FILE)
    secrets_lower = {e[0].lower(): e for e in secrets}

    # 2. Load Promissed-Land entries (1-2 words only)
    promissed = load_entries(PROMISSED_FILE)

    # 3. Merge: Secrets first, then Promissed, then Supplement until 1000
    seen = set(secrets_lower.keys())
    result = list(secrets_lower.values())

    for e in promissed:
        if len(result) >= TARGET:
            break
        w, k, ipa, t = e
        if w.lower() not in seen:
            seen.add(w.lower())
            result.append(e)

    for e in SUPPLEMENT:
        if len(result) >= TARGET:
            break
        w, k, ipa, t = e
        if w.lower() not in seen:
            seen.add(w.lower())
            result.append(e)

    # 4. Trim to exactly TARGET
    result = result[:TARGET]

    # 5. Sort by first letter, then alphabetically
    def key_func(e):
        first = e[0][0].upper() if e[0] else " "
        return (first, e[0].lower())

    result = sorted(result, key=key_func)

    # 6. Load quiz from Secrets
    quiz_section = load_quiz(SECRETS_FILE)

    # 7. Build output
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
        section_entries = [e for e in result if e[0] and e[0][0].upper() == s]
        if section_entries:
            out.append(f"  【 {s} 】")
            for w, k, ipa, t in sorted(section_entries, key=lambda x: x[0].lower()):
                out.append(f"{w}\t{k}\t{ipa}\t{t}")
            out.append("")

    out.append("")
    out.append(quiz_section)

    with open(SECRETS_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    one_word = sum(1 for e in result if word_count(e[0]) == 1)
    two_word = sum(1 for e in result if word_count(e[0]) == 2)
    print(f"Expanded to {len(result)} entries (1-word: {one_word}, 2-word: {two_word})")


if __name__ == "__main__":
    main()
