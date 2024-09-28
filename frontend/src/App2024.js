import React, { Component} from "react"
import {withRouter} from 'react-router-dom'
import './App.css'
import dog_png from"./static/dog.jpg"
import { Input,Button,Space } from 'antd'

import { Popup } from 'antd-mobile'
import Page_talk2AI from "./Page_talk2AI"
import Compo_ImageComponent from "./Compo_ImageComponent"

import { 
	SendOutlined,
	LoadingOutlined,
	SettingOutlined,
	UserOutlined,
	UserAddOutlined,
	CloseOutlined,
	CloseCircleOutlined,
	CloudUploadOutlined,
	CheckCircleOutlined,
	AudioOutlined,
	SoundOutlined,
	PhoneOutlined,
	MessageOutlined,
	LeftCircleOutlined
} from '@ant-design/icons';


import mood_neutral from "./static/mood_neutral.png"
import mood_happiness from "./static/mood_happiness.png"
import mood_anger from "./static/mood_anger.png"
import mood_sadness from "./static/mood_sadness.png"
import mood_fear from "./static/mood_fear.png"
import mood_surprise from "./static/mood_surprise.png"


var mood = {
	"neutral":mood_neutral,
	"happiness":mood_happiness,
	"anger":mood_anger,
	"sadness":mood_sadness,
	"fear":mood_fear,
	"surprise":mood_surprise
}


// var catSaying = "sdasadasd"

//pin1
class App extends Component {

	state = {	
		catSaying:"こんにちは！!wwwwww",
		inputting :"",
		ifWaitingRespone:false,
		ifShowMessage:true,
		mood:"neutral"
	}


	requireGPT = async(prompt)=>{

	
		var prompt_1 = "あなたが犬だと仮定して、次の文章に犬語で答えてください:"+prompt+"?"
		
		var url = "http://13.239.35.236:8000/usechatgpt"
		let response= await fetch(url,{
			method: 'post',
			body: JSON.stringify({
				prompt:prompt_1
			}), // 请求参数，JSON.stringify() JS 数据对象转换为 JSON 字符串
			headers: {
				'Content-Type': 'application/json'
			}
		})
		let result = await response.json().then()
		this.setState({catSaying:result})
		
	}

	clickSend =()=>{

		var inputting = this.state.inputting
		this.requireGPT(inputting)

	}


	recieveChat =(value)=>{
		console.log(value.target.value)
		this.setState({inputting:value.target.value})

	}



	render() {


		var height = document.documentElement.clientHeight
		var width = document.documentElement.clientWidth
		


		return(
			
			<div>

				<div style={{
					backgroundColor:"#d8d8d8",
					paddingTop:height/11,
					height:height * 0.75,
					width:width-20,
					textAlign:"center",
					position:"relative"

					}}>

					<UserOutlined 
						style={{
						fontSize:300,
						color:"#c1c1c1",
						marginTop:height*0.75 / 2-150,
						// position:"absolute",
						// bottom:10,
						// left:10
						}}/>
						
				</div>

				


				
				<div style={{height:height*0.04}}/>
				<Space style={{marginLeft:width/4}}>
					<Button size="large" type="primary" shape="circle" icon={<SoundOutlined />} />
					<Button size="large" type="primary" shape="circle" icon={<AudioOutlined />} />
					<Button size="large" type="primary" shape="circle" danger icon={<PhoneOutlined />} />
					{/* <Button>btn1</Button>
					<Button>btn1</Button> */}
				</Space>


				<Button size="large" type="link" shape="circle" icon={<MessageOutlined />} 
					style={{
					position:"absolute",
					top:0,
					right:0
					}}
					onClick={()=>{
						this.setState({ifShowMessage:true})
					}}
					/>



				<Popup
					visible={this.state.ifShowMessage}
					onMaskClick={() => {
						this.setState({ifShowMessage:false})
					}}
					onClose={() => {
						this.setState({ifShowMessage:false})
					}}
					bodyStyle={{ height:height}}
					>

					



					<div style={{
						// backgroundColor:"#d8d8d8",
						// paddingTop:height/11,
						marginBottom:10,
						paddingLeft:10,
						height:height * 0.5,
						width:width-10,
						// textAlign:"center",
						position:"relative"

						}}>
						<LeftCircleOutlined 
							style={{fontSize:30,marginLeft:10,marginTop:10,marginBottom:10}}
							onClick={()=>{
								this.setState({ifShowMessage:false})
							}}
							/>

						<Compo_ImageComponent 
							src={mood[this.state.mood]}
							width = {width-20}
							height = {height/2 -50}
							
							/>
						

						
						
					</div>

					<Page_talk2AI
						report = {"test"}
						password = {"123"}
						type = {"type"}
						item = {this.state.current_item}
						changeMood = {(newMood)=>{

							// console.log(newMood)
							this.setState({mood:newMood})

						}}

						// refreshKey = {this.state.refreshKey_talk2AI}
						/>

				</Popup>
				
			</div>

			
			
			
		)

  	}
}

export default withRouter(App)