import { useState } from "react";
import "./App.css";
import Login from "./Login";
import logo from "./assets/logo.png";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer
} from "recharts";


function App() {

  const [user, setUser] = useState(null);

  const [question, setQuestion] = useState(
    "Which store needs attention today and why?"
  );

  const [businessDate, setBusinessDate] = useState(
  "2026-08-03"
  );

  const [answer, setAnswer] = useState("");

  const [stores, setStores] = useState([]);

  const highestOT = stores.length
  ?
  [...stores].sort(
  (a,b)=>b.overtime_hours - a.overtime_hours
  )[0]
  :
  null;


  const highestRevenue = stores.length
  ?
  [...stores].sort(
  (a,b)=>b.revenue - a.revenue
  )[0]
  :
  null;


  const lowestTicket = stores.length
  ?
  [...stores].sort(
  (a,b)=>a.average_ticket - b.average_ticket
  )[0]
  :
  null;

  const regionalBenchmark = stores.length
  ?
  {
  avgOT:
    stores.reduce(
      (sum,s)=>sum+s.overtime_hours,
      0
    ) / stores.length,


  avgTicket:
    stores.reduce(
      (sum,s)=>sum+s.average_ticket,
      0
    ) / stores.length,


  avgLabor:
    stores.reduce(
      (sum,s)=>sum+s.labor_cost,
      0
    ) / stores.length
  }
  :
  null;

  const [priority, setPriority] = useState(null);

  const [topStore, setTopStore] = useState(null);

  const [opportunity, setOpportunity] = useState(null);

  const [loading, setLoading] = useState(false);

  const [aiResponse,setAiResponse] = useState("");

  const [comparison, setComparison] = useState(null);

  const [comparisonSummary, setComparisonSummary] = useState("");

  const [riskStores, setRiskStores] = useState([]);

  const [totals, setTotals] = useState(null);

const [actionPlan, setActionPlan] = useState([]);

  if(!user){

    return (

      <Login

        onLogin={(loggedUser)=>
          setUser(loggedUser)
        }

      />

    );

  }



async function askAI(){

  setLoading(true);


  try{


    const response = await fetch(

      `http://localhost:8000/ask-regional-ai?question=${encodeURIComponent(question)}&business_date=${businessDate}`,

      {
        method:"POST"
      }

    );


    const data = await response.json();


    const aiAnswer = data.answer || "";

    setAnswer(aiAnswer);

  const allStores = data.data.stores.map(store => ({
  ...store,
  short_name: store.store
    .replace("Tacos La Villa - ", "")
    .split(" - ")[0]
  }));

    setStores(allStores);



    const totalRevenue =
      allStores.reduce(
        (sum,s)=>sum+s.revenue,
        0
      );


    const totalOrders =
      allStores.reduce(
        (sum,s)=>sum+s.orders,
        0
      );


    const totalOT =
      allStores.reduce(
        (sum,s)=>sum+s.overtime_hours,
        0
      );


    setTotals({

      revenue: totalRevenue,

      orders: totalOrders,

      overtime: totalOT,

      ticket: totalRevenue / totalOrders

    });



    const highestOT =
      [...allStores].sort(
        (a,b)=>
        b.overtime_hours-a.overtime_hours
      )[0];


    const highestRevenue =
      [...allStores].sort(
        (a,b)=>
        b.revenue-a.revenue
      )[0];


    const lowestTicket =
      [...allStores].sort(
        (a,b)=>
        a.average_ticket-b.average_ticket
      )[0];



    setPriority(highestOT);

    setTopStore(highestRevenue);

    setOpportunity(lowestTicket);



    const avgOT =
      totalOT / allStores.length;



    const avgLabor =
      allStores.reduce(
        (sum,s)=>sum+s.labor_cost,
        0
      ) / allStores.length;



    const rankedRisk = allStores.map(store=>{


      let score = 0;

      let reasons=[];



      if(store.overtime_hours > avgOT + 10){

        score += 40;

        reasons.push(
          "🚨 Above regional overtime average"
        );

      }



      if(store.labor_cost > avgLabor + 500){

        score += 30;

        reasons.push(
          "💰 Above regional labor cost"
        );

      }



      if(store.average_ticket < 22){

        score += 20;

        reasons.push(
          "📉 Low average ticket"
        );

      }



      if(reasons.length===0){

        reasons.push(
          "✅ Performing near regional average"
        );

      }



      return {

        ...store,

        risk_score: Math.min(score,100),

        reasons

      };


    })
    .sort(
      (a,b)=>
      b.risk_score-a.risk_score
    );



    setRiskStores(rankedRisk);
    const actions = rankedRisk
.slice(0,3)
.map(store => ({

  store: store.store,

  issue:
    store.reasons.join(", "),

  recommendation:
    store.risk_score >= 60
    ?
    "Review labor scheduling and reduce inefficiencies."
    :
    "Monitor performance and look for improvement opportunities."

}));


setActionPlan(actions);
const executiveSummary = `

🚨 Priority Store

${highestOT.store}

Why:
• Overtime: ${highestOT.overtime_hours.toFixed(1)} hours
• Labor Cost: $${highestOT.labor_cost.toLocaleString()}
• Revenue: $${highestOT.revenue.toLocaleString()}


🏆 Top Performer

${highestRevenue.store}

Revenue:
$${highestRevenue.revenue.toLocaleString()}


⚠ Opportunity

${lowestTicket.store}

Average Ticket:
$${lowestTicket.average_ticket.toFixed(2)}


🎯 Recommended Action

Review labor scheduling at ${highestOT.store}.
Focus on reducing overtime while maintaining sales.

`;

setAnswer(executiveSummary);

  }


  catch(error){

    setAnswer(
      "Unable to connect to Toast AI."
    );

  }


  setLoading(false);

}

async function generateReport(){

  try{

    await fetch(
      `http://localhost:8000/generate-report?business_date=${businessDate}`,
      {
        method:"POST"
      }
    );


    window.open(
      "http://localhost:8000/download-report",
      "_blank"
    );


  }

  catch(error){

    alert(
      "Unable to generate report"
    );

  }

}



async function compareDates(){

  try{


    const current = businessDate;


    const previousDate = new Date(current);


    previousDate.setDate(
      previousDate.getDate()-1
    );


    const previous =
      previousDate
      .toISOString()
      .split("T")[0];



    const response = await fetch(

      `http://localhost:8000/compare/${current}/${previous}`

    );


    const data = await response.json();


    setComparison(data);



    setComparisonSummary(

`
📊 Regional Performance Summary

Revenue changed by $${data.revenue.change.toLocaleString()} compared to yesterday.

Average ticket changed by $${data.average_ticket.change.toFixed(2)}.

Labor hours changed by ${data.labor_hours.change.toFixed(1)} hours.

Overtime changed by ${data.overtime_hours.change.toFixed(1)} hours.

Recommended Action:
Review sales opportunities while maintaining labor efficiency.
`

    );


  }

  catch(error){

    alert(
      "Unable to compare dates"
    );

  }

}





return (

<div className="dashboard">


<div className="brand">

<div className="dashboard-header">

  <img
    src={logo}
    alt="Tacos La Villa"
    className="dashboard-logo"
  />


  <p>
    Toast AI Operations Dashboard
  </p>

</div>

</div>




<div className="date-picker">

<label>
Business Date:
</label>


<input
type="date"

value={businessDate}

onChange={
e=>setBusinessDate(
e.target.value
)
}

/>

</div>

<div className="search">


<input

value={question}

onChange={
e=>setQuestion(
e.target.value
)
}

/>



<button
onClick={askAI}
>

{
loading
?
"Analyzing..."
:
"Ask AI"
}

</button>


</div>

{answer && (

<div className="ai-response-card">

<h2>
🤖 AI Response
</h2>

<pre>
{answer}
</pre>


</div>

)}

{aiResponse && (

<div className="ai-response-card">

<h2>
🤖 AI Recommendation
</h2>

<p>
{aiResponse}
</p>

</div>

)}

<div className="executive">

<div className="ai-status-card">

<h3>
🤖 AI System Status
</h3>

<div className="status-row">

<p>
Operational Analysis:
</p>

<span className="active">
🟢 Active
</span>

</div>


<div className="status-row">

<p>
Claude Reasoning:
</p>

<span className="pending">
🟡 Ready for Integration
</span>

</div>


</div>

<div className="daily-briefing-card">

<h2>
☀️ Daily Regional Briefing
</h2>


<p>
Good morning. Here is where your attention should go today.
</p>


<div className="brief-item">

<h3>
🚨 First Priority
</h3>

<p>
Tacos La Villa - Fresno - 1904 W Olive Ave
</p>

<p>
High overtime:
26.0 hours
</p>

<p>
Labor Cost:
$2,286.44
</p>

</div>



<div className="brief-item">

<h3>
💰 Biggest Opportunity
</h3>

<p>
Improve average ticket performance
</p>

<p>
Current:
$21.83
</p>

<p>
Regional Average:
$23.78
</p>

</div>



<div className="brief-item">

<h3>
🏆 Top Performer
</h3>

<p>
Tacos La Villa - Porterville
</p>

<p>
Revenue:
$10,843.57
</p>

</div>



<div className="brief-item">

<h3>
🎯 Recommended First Action
</h3>

<p>
Review Fresno staffing schedule and reduce unnecessary overtime while maintaining sales coverage.
</p>

</div>


</div>

<h2>
🤖 AI Executive Briefing
</h2>


<div className="executive-grid">


<div className="exec-card red">

<h3>
🚨 Priority Store
</h3>

<h2>
{highestOT?.store || "Waiting"}
</h2>

<p>
Overtime:
{highestOT?.overtime_hours?.toFixed(1) || 0} hrs
</p>

<p>
Labor:
${highestOT?.labor_cost?.toLocaleString() || 0}
</p>

<p>
Revenue:
${highestOT?.revenue?.toLocaleString() || 0}
</p>

</div>



<div className="exec-card green">

<h3>
🏆 Top Performer
</h3>

<h2>
{highestRevenue?.store || "Waiting"}
</h2>

<p>
Revenue:
${highestRevenue?.revenue?.toLocaleString() || 0}
</p>

<p>
Orders:
{highestRevenue?.orders || 0}
</p>

</div>



<div className="exec-card yellow">

<h3>
⚠ Opportunity
</h3>

<h2>
{lowestTicket?.store || "Waiting"}
</h2>

<p>
Average Ticket:
${lowestTicket?.average_ticket?.toFixed(2) || 0}
</p>

</div>


</div>

<div className="benchmark-card">

<h3>
📊 Regional Benchmark
</h3>


<p>
Average Overtime:
{
regionalBenchmark
?
regionalBenchmark.avgOT.toFixed(1)
:
0
}
 hrs
</p>


<p>
Average Ticket:
$
{
regionalBenchmark
?
regionalBenchmark.avgTicket.toFixed(2)
:
0
}
</p>


<p>
Average Labor Cost:
$
{
regionalBenchmark
?
regionalBenchmark.avgLabor.toFixed(2)
:
0
}
</p>


</div>

<div className="recommendation-card">

<h3>
🎯 Recommended Action
</h3>

<p>

{
highestOT
?
`Review labor scheduling at ${highestOT.store}. Reduce overtime while maintaining sales coverage.`
:
"Run AI analysis to generate recommendations."
}

</p>


</div>


</div>


<div className="quick-actions">


<button
onClick={()=>
setQuestion(
"Which store needs attention today and why?"
)
}
>
🚨 Store Attention
</button>



<button
onClick={compareDates}
>
📅 Compare Yesterday
</button>



<button
onClick={()=>
setQuestion(
"Give me a regional performance briefing"
)
}
>
📊 Performance
</button>



<button
onClick={()=>
setQuestion(
"Which stores have labor problems?"
)
}
>
👥 Labor
</button>



<button
onClick={()=>
setQuestion(
"What are the biggest sales opportunities?"
)
}
>
💰 Sales
</button>



<button
onClick={generateReport}
>
📄 Generate Executive Report
</button>



</div>


<div className="kpi-row">


<div className="kpi-card">

<h3>
💰 Revenue
</h3>

<p>
{
stores.reduce(
(total, store) => total + store.revenue,
0
).toLocaleString(
"en-US",
{
style:"currency",
currency:"USD"
}
)
}
</p>

</div>



<div className="kpi-card">

<h3>
👥 Labor Cost
</h3>

<p>
{
stores.reduce(
(total, store) => total + store.labor_cost,
0
).toLocaleString(
"en-US",
{
style:"currency",
currency:"USD"
}
)
}
</p>

</div>



<div className="kpi-card">

<h3>
🏪 Stores
</h3>

<p>
{
stores.length
}
</p>

</div>



<div className="kpi-card">

<h3>
⏰ Overtime
</h3>

<p>
{
stores.reduce(
(total, store) => total + store.overtime_hours,
0
).toFixed(1)
}
 hrs
</p>



</div>

<div className="risk-section">

<h2>
🚦 Store Risk Overview
</h2>


<div className="risk-grid">

{
[...stores]
.sort(
(a,b)=>b.overtime_hours - a.overtime_hours
)
.map((store)=>(

<div

className={`risk-card ${
store.overtime_hours > 20
?
"danger-card"
:
store.labor_cost > 2000
?
"warning-card"
:
"good-card"
}`}

key={store.store}

>

<h3>
{store.store}
</h3>


<p>

{
store.overtime_hours > 20 ?

"🔴 Needs Attention"

:

store.labor_cost > 2000 ?

"🟡 Watch"

:

"🟢 Healthy"

}

</p>


<p>
Revenue:
${store.revenue.toLocaleString()}
</p>


<p>
Overtime:
{store.overtime_hours.toFixed(1)} hrs
</p>


<p>
Avg Ticket:
${store.average_ticket.toFixed(2)}
</p>


</div>

))

}

</div>

</div>

</div>





<div className="kpi-row">


<div className="card green">

<h3>
💰 Revenue
</h3>

<h2>
${totals?.revenue.toLocaleString() || 0}
</h2>

</div>



<div className="card blue">

<h3>
📦 Orders
</h3>

<h2>
{totals?.orders || 0}
</h2>

</div>



<div className="card yellow">

<h3>
🎟 Avg Ticket
</h3>

<h2>
${totals?.ticket?.toFixed(2) || 0}
</h2>

</div>



<div className="card red">

<h3>
⏱ Overtime
</h3>

<h2>
{totals?.overtime?.toFixed(1) || 0} hrs
</h2>

</div>


</div>





<div className="cards">


<div className="card red">

<h3>
🚨 Priority Store
</h3>


<h2>
{priority?.store || "Waiting"}
</h2>


<p>
Overtime:
{priority?.overtime_hours || 0} hrs
</p>


<p>
Labor:
${priority?.labor_cost || 0}
</p>

</div>




<div className="card green">

<h3>
🏆 Top Performer
</h3>


<h2>
{topStore?.store || "Waiting"}
</h2>


<p>
Revenue:
${topStore?.revenue || 0}
</p>


<p>
Orders:
{topStore?.orders || 0}
</p>

</div>




<div className="card yellow">

<h3>
⚠ Opportunity
</h3>


<h2>
{opportunity?.store || "Waiting"}
</h2>


<p>
Average Ticket:
${opportunity?.average_ticket || 0}
</p>

</div>


</div>

<div className="table-card">

<h2>
📊 Store Performance Ranking
</h2>


<table>

<thead>

<tr>

<th>Rank</th>
<th>Store</th>
<th>Revenue</th>
<th>Orders</th>
<th>Avg Ticket</th>
<th>OT Hours</th>

</tr>

</thead>


<tbody>

{
[...stores]
.sort(
(a,b)=>b.revenue-a.revenue
)
.map(
(store,index)=>(

<tr key={store.store}>

<td>
{index+1}
</td>

<td>
{store.store}
</td>

<td>
${store.revenue.toLocaleString()}
</td>

<td>
{store.orders}
</td>

<td>
${store.average_ticket}
</td>

<td>
{store.overtime_hours}
</td>

</tr>

))

}

</tbody>

</table>

</div>





<div className="chart-section">

<h2>
💰 Revenue By Store
</h2>


<ResponsiveContainer
width="100%"
height={450}
>

<BarChart data={stores} layout="vertical">

<XAxis type="number" />

<YAxis dataKey="short_name" type="category" width={120}/>

<Tooltip/>

<Bar dataKey="revenue"/>

</BarChart>


</ResponsiveContainer>


</div>





<div className="chart-section">

<h2>
👥 Labor Cost By Store
</h2>


<ResponsiveContainer
width="100%"
height={450}
>

<BarChart data={stores} layout="vertical">

<XAxis type="number" />

<YAxis dataKey="short_name" type="category" width={120}/>


<Tooltip/>

<Bar dataKey="labor_cost"/>

</BarChart>


</ResponsiveContainer>


</div>





<div className="chart-section">

<h2>
⏱ Overtime By Store
</h2>


<ResponsiveContainer
width="100%"
height={450}
>

<BarChart data={stores} layout="vertical">

<XAxis type="number" />

<YAxis dataKey="short_name" type="category" width={120}/>


<Tooltip/>

<Bar dataKey="overtime_hours"/>

</BarChart>


</ResponsiveContainer>


</div>





<div className="risk-section">


<h2>
🔥 Store Risk Ranking
</h2>


{

riskStores
.slice(0,3)
.map(
(store,index)=>(


<div
className="summary-card"
key={store.store}
>


<h3>
#{index+1} {store.store}
</h3>


<h2>
Risk Score:
{store.risk_score}/100
</h2>


<p>
Overtime:
{store.overtime_hours} hrs
</p>


<p>
Labor:
${store.labor_cost}
</p>


<ul>

{
store.reasons.map(
(reason)=>(
<li key={reason}>
{reason}
</li>
)
)

}

</ul>


</div>


))

}


</div>





{

comparison && (

<div className="comparison">

<h2>
📅 Yesterday vs Today
</h2>


<div className="cards">


<div className="card green">

<h3>
💰 Revenue
</h3>

<h2>
${comparison.revenue.current.toLocaleString()}
</h2>

<p>
Change: ${comparison.revenue.change.toLocaleString()}
</p>

</div>



<div className="card yellow">

<h3>
🎟 Average Ticket
</h3>

<h2>
${comparison.average_ticket.current.toFixed(2)}
</h2>

<p>
Change: ${comparison.average_ticket.change.toFixed(2)}
</p>

</div>



<div className="card blue">

<h3>
👥 Labor Hours
</h3>

<h2>
{comparison.labor_hours.current.toFixed(1)} hrs
</h2>

<p>
Change: {comparison.labor_hours.change.toFixed(1)} hrs
</p>

</div>



<div className="card red">

<h3>
⏱ Overtime
</h3>

<h2>
{comparison.overtime_hours.current.toFixed(1)} hrs
</h2>

<p>
Change: {comparison.overtime_hours.change.toFixed(1)} hrs
</p>

</div>


</div>


</div>

)

}



<div className="action-plan">

<h2>
📋 AI Action Plan
</h2>


{
actionPlan.map((item,index)=>(

<div 
className="summary-card"
key={item.store}
>

<h3>
#{index+1} {item.store}
</h3>


<p>
<strong>Issue:</strong>
</p>

<p>
{item.issue}
</p>


<p>
<strong>Recommendation:</strong>
</p>

<p>
{item.recommendation}
</p>


</div>

))

}


</div>



</div>

);

}




export default App;